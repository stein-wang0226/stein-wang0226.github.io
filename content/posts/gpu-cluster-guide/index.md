---
title: "GPU 集群与 AI 基础设施：从资源申请到训练执行"
---

同一份训练代码能在单机 8 卡运行，换到共享集群却可能卡在排队、Pod 放置或进程组初始化。本文沿着一个 4 节点、每节点 8 卡的例子，说明每一层接收什么请求、分配什么资源，以及从哪里定位阻塞。读者只需了解容器和训练进程的基本概念。配置、卡数与指标均为教学示例，未在生产集群执行。

## GPU 集群的职责分层 {#architecture}

| 层级 | 处理的对象 | 常见组件 |
| --- | --- | --- |
| 应用 | 预训练、SFT、Agentic RL、推理与评测 | 训练脚本、RL 控制器、推理服务 |
| 模型执行 | 参数、梯度、优化器状态和推理批次 | FSDP、DeepSpeed、Megatron、vLLM、SGLang |
| 分布式执行与工作流 | 进程组、任务、Actor 和工作流步骤 | PyTorch Distributed、Ray、Argo、Kubeflow |
| 集群资源管理 | 作业准入、节点分配和 Pod 放置 | Kubernetes、Kueue、Volcano、Slurm |
| 基础设施 | GPU、CPU、内存、互连和存储 | Linux、CUDA、NCCL、NVLink、InfiniBand、RoCE |

一次作业可以只用 Slurm 启动 `torchrun`，也可以用 Kubernetes 承载一个 Ray 集群。先弄清环境已经提供哪一层，再决定要自己管理哪一层。模型如何分片和通信可接着读[训练方法与系统](/llm-training-lifecycle/#training-methods-systems)及[分布式训练实现参考](/distributed-training-guide.html)。

## Kubernetes 与 Slurm 怎样分配 GPU {#frameworks}

| 工具 | 调度对象 | 典型用法 |
| --- | --- | --- |
| Kubernetes | Pod → Node | 容器化训练作业和常驻推理服务 |
| Slurm | Job / Job Step → 计算节点与 GRES | 共享科研算力、批训练和交互式分配 |
| Ray | Task / Actor → Ray 节点 | 在已有算力上组织 rollout、评分和数据处理 |

### Kubernetes 单节点 8 卡 Job {#k8s}

API Server 接收 Job，控制器创建 Pod，调度器选择节点，节点上的 kubelet 通过容器运行时启动容器。NVIDIA Device Plugin 将 GPU 作为扩展资源暴露给 Kubernetes。GPU Operator 可部署和管理 GPU 软件栈，所启用的组件取决于集群配置。

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: llm-training
spec:
  template:
    spec:
      restartPolicy: Never
      containers:
        - name: trainer
          image: llm-training:v1
          command: ["torchrun"]
          args: ["--standalone", "--nproc-per-node=8", "train.py"]
          resources:
            limits:
              nvidia.com/gpu: 8
```

镜像须提供 `torchrun` 和 `train.py`，Pod 还需要匹配节点、设备插件和队列策略。一个 Pod 放置到一台节点，因此这个 Job 需要某一台合格节点同时提供 8 张 GPU。排查时先看 `kubectl describe pod <pod>` 的事件，容器启动后再看 `kubectl logs <pod>`。多节点训练需要多个 Pod，并另行配置节点身份、rendezvous 和节点间网络。

### Slurm 跨 4 节点启动 32 个训练进程 {#slurm}

Slurm 接收批任务并分配节点和 GPU GRES。下面用 `srun` 在每个节点启动 1 个 `torchrun`，每个 `torchrun` 再创建 8 个本地训练进程。站点需要按分区、GRES、任务绑卡规则及网络调整参数。

```bash
#!/bin/bash
#SBATCH --job-name=llm-training
#SBATCH --nodes=4
#SBATCH --ntasks-per-node=1
#SBATCH --gpus-per-node=8
#SBATCH --time=48:00:00

export MASTER_ADDR=$(scontrol show hostnames "$SLURM_JOB_NODELIST" | head -n 1)
# Choose a reachable, unused port according to the cluster policy.
export MASTER_PORT=29500
srun bash -c 'torchrun --nnodes=4 --nproc-per-node=8 \
  --node-rank="$SLURM_NODEID" --master-addr="$MASTER_ADDR" \
  --master-port="$MASTER_PORT" train.py'
```

四个节点的启动器应分别取得 node rank 0 至 3，所有进程使用同一个 rendezvous 地址，进程组的 `WORLD_SIZE` 应为 32。先用 `squeue` 查排队原因，再用作业日志和 `sacct` 区分启动失败、进程退出和资源耗尽。

## Ray 把应用任务放到已分配的资源上 {#ray}

Task 适合一次性调用，Actor 可以将模型常驻在 worker 进程中。Ray 的资源数量用于逻辑调度。底层设备分配及进程隔离由运行环境和所用组件共同承担。KubeRay 管理 Kubernetes 上的 RayCluster、RayJob 和 RayService。

```python
import ray

ray.init(address="auto")

@ray.remote(num_gpus=1)
class RolloutWorker:
    def generate(self, prompt):
        return model_generate(prompt)

workers = [RolloutWorker.remote() for _ in range(8)]
results = ray.get([
    worker.generate.remote(prompt)
    for worker, prompt in zip(workers, prompts)
])
```

示例假设 Ray 集群可用并提供至少 8 个可调度 GPU，且应用已实现 `model_generate` 并提供 8 个 `prompts`。需要多个 Actor 一起获得资源时，可用 Placement Group 预留一组逻辑资源。每一组 bundle 的资源必须能在单个 Ray 节点满足，例如一个含 8 GPU 的 bundle 无法跨两台只剩 4 GPU 的节点。

## 集群总计有 32 张空闲卡，为什么仍在排队？ {#scheduler}

考虑一个需要 4 个训练 Pod 的作业，每个 Pod 申请 8 张整卡。若 8 台节点各剩 4 张卡，集群共有 32 张空闲卡，但 4 个 Pod 都无法放置。若另一个布局有 3 台节点各剩 8 张卡，还有 2 台节点各剩 4 张卡，逐个放置时可能先启动 3 个 Pod，最后一个仍在 Pending，已启动的进程会等待它加入。把资源整理为 4 台各有 8 张卡且满足拓扑约束的节点后，才具备这一作业所需的放置条件。

| 机制 | 解决的问题 |
| --- | --- |
| Kueue | 按队列、资源类型和配额做工作负载准入。配额借用、公平共享、抢占和拓扑约束取决于实际配置。 |
| Kubernetes Scheduler | 按实际 GPU 请求和其他约束将 Pod 绑定到具体节点。 |
| Volcano / KAI Scheduler | 提供面向 AI 批任务的调度能力。固定规模作业使用成组调度时，应将最小成员数设置为实际需要同时就绪的规模。 |
| PyTorch rendezvous | 让已启动的进程发现彼此并组成进程组。需要核对成员数、地址、端口及网络连通性。 |

队列准入、节点放置和进程 rendezvous 有各自的等待原因。作业卡住时，按这个顺序查事件，比只看集群空闲 GPU 总数更容易定位。

### 整卡、MIG 与共享 GPU

| 方式 | 分配和隔离特点 |
| --- | --- |
| 整卡 | 适合要求显存容量、通信拓扑或稳定运行表现的训练。 |
| MIG | 在支持的 GPU 上按实例规格切分计算和显存资源，提供硬件级隔离。 |
| Time-Slicing | 多个工作负载分时使用同一块卡，显存和故障域继续共享。 |
| MPS | 允许多个 CUDA 进程共享 GPU 执行资源，需根据部署方式核对进程间边界。 |
| HAMi | 软件层设备共享和细粒度资源分配，隔离能力取决于设备和配置。 |

在一张 80 GB 卡上给四个评测任务各设 20 GB 显存额度，只说明配置的容量边界。部署前还要考虑计算争用、内存带宽、故障影响范围和长尾延迟。

## Agentic RL 中的资源和数据流 {#rl}

一种部署方式是在 Slurm 或 Kubernetes 上运行 Ray，由 RL 控制器组织训练、rollout、奖励和环境 worker。训练 worker 通过 FSDP 或 Megatron 更新策略，rollout worker 使用 vLLM 或 SGLang 生成轨迹，环境 worker 执行工具动作，verifier 或奖励模型产生训练信号。一次交接如下。

```text
策略权重 → Rollout → 环境交互 / 验证 → 奖励
        → Advantage → Trainer 更新 → 同步新权重 → 下一批 Rollout
```

训练与推理共置时要管理显存和执行时段。分离部署允许分别扩容，也引入权重传输、轨迹版本和策略滞后的问题。可在[后训练框架与异步更新](/llm-posttraining/#posttraining-frameworks)继续了解版本差和训练偏差。

| 症状 | 优先核对的证据 |
| --- | --- |
| 作业迟迟未启动 | 工作负载准入状态、队列配额、Pod 事件、节点空闲形状和拓扑 |
| 进程组初始化卡住 | 预期与实际 rank、rendezvous 地址、网络连通性、NCCL 初始化日志 |
| Rollout 出现长尾 | P95/P99 轨迹耗时、生成吞吐、工具或环境步骤耗时 |
| Trainer 经常等待 | 训练队列深度、每步耗时、流水线空闲时间、GPU 利用率及 MFU 的统计口径 |
| 权重交接成为瓶颈 | 同步耗时、采样策略版本、训练时采用的策略版本 |
| 环境失败率上升 | 按失败原因统计完成率、重试率和恢复率，检查重复轨迹 |

## 学习路线与技术选型 {#roadmap}

先在单节点跑通镜像、存储与 GPU 申请，再做一次小规模跨节点 rendezvous 和通信测试。接下来核对队列策略、整组放置与 GPU 拓扑。只有业务需要多个长期 worker 或异步阶段时，再加 Ray 等应用层运行时。

| 场景 | 可作为起点的组合 |
| --- | --- |
| 科研批训练 | Slurm + torchrun + FSDP 或 Megatron |
| 多租户训练平台 | Kubernetes + GPU Operator + 队列准入或成组调度 |
| Agentic RL | Slurm 或 Kubernetes + Ray + 训练后端、推理后端和环境 |
| 在线推理 | Kubernetes + 推理引擎，需要服务编排时考察 KServe 或 Ray Serve |
| 小型评测共用 GPU | 先定隔离和延迟目标，再选 MIG、分时或软件共享 |

平台落地时还需要把跨节点网络、共享或对象存储、checkpoint 恢复以及 GPU 指标接入同一条排障链路。可先用短作业测量集合通信、数据读取和一次 checkpoint 恢复，再规划完整训练规模。

## 官方资料 {#sources}

- GPU 资源申请与软件栈。[Kubernetes · Schedule GPUs](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/) · [NVIDIA · GPU Operator](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/)
- 批任务资源与进程启动。[SchedMD · GRES Scheduling](https://slurm.schedmd.com/gres.html) · [PyTorch · torchrun](https://docs.pytorch.org/docs/stable/elastic/run.html)
- 队列准入与成组调度。[Kueue · Overview](https://kueue.sigs.k8s.io/docs/overview/) · [Volcano · PodGroup](https://volcano.sh/docs/concepts/podgroup/) · [KAI Scheduler](https://github.com/kai-scheduler/KAI-Scheduler)
- 应用层资源预留与部署。[Ray · Resources](https://docs.ray.io/en/latest/ray-core/scheduling/resources.html) · [Ray · Placement Groups](https://docs.ray.io/en/latest/ray-core/scheduling/placement-group.html) · [KubeRay](https://docs.ray.io/en/latest/cluster/kubernetes/index.html) · [verl](https://verl.readthedocs.io/en/latest/)
- GPU 共享与隔离。[NVIDIA · MIG](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/) · [NVIDIA · Time-Slicing](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/gpu-sharing.html) · [NVIDIA · MPS](https://docs.nvidia.com/deploy/mps/index.html) · [HAMi](https://project-hami.io/)
