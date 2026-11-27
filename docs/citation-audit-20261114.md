# 全博客章节引用审计（2026-11-14）

本次完整检查目录中的 66 个本地页面（48 章、8 个系列入口、10 篇文章，含 1 篇归档），以及两个外部站点的 20 个章节。已修改 63 个本地页面，给算法、理论、框架和 benchmark 增加就近的原论文、原始出版页及官方资料链接。

## 结果与统计口径

- 新增章节来源区块：480 个；这些区块内共有 1611 个链接。
- 将 263 处已核对的纯文本 arXiv 编号改为可点击链接。
- 当前正文按 h2/h3 划分为 876 个片段；这是检查范围，不是“全部科学结论已验证”的比例。
- 引用登记、构建、原研究单元/锚点/公式与历史内容保留检查通过；具体证据见同名 JSON。
- 两个外部站点的 20 个章节已读取；19 个未检测到当前正文出处链接。独立站点未作修改，仍需在各自仓库补齐。

## 重要修订与未确认内容

- DFM：当前论文改为 [2407.15595v2](https://arxiv.org/abs/2407.15595v2)；FS-DFM 改为 [2509.20624v5](https://arxiv.org/abs/2509.20624v5)。原错误卡片保留在冻结历史中，并提示以当前说明为准。
- StepPO 的 2604.18401v1 与后续 CAPO v5 分开链接和说明；不能因为最新版本改名就把旧版本判为错误。
- 补充 MOPD 与 IM-MOPD、PPO/TRPO/GAE、扩散参数化、VAE/视觉 tokenizer、Agentic RL、推理运行时、训练框架与 benchmark 的相关来源。
- 明确 Chinchilla 缩放关系、ARPO/GiGPO 的机制归属、LlamaGen/OpenMAGVIT 的 tokenizer 归属及厂商吞吐数字的比较条件。
- DA-VAE 等未能对应确定原论文的名称，以及部分性能/因果断言，已显式标注待核验。最新论文的标题和版本核对不等于其性能结论已复现。
- 归档版 RL 题库保留原样；其无就近引用的片段也列入清单。

## 全部本地页面

| 页面 | 状态 | 正文片段 | 有就近链接 | 无就近链接，需结合上下文复核 |
| --- | --- | ---: | ---: | ---: |
| [Agent 系统：检索、规划与安全](/agent-systems/) | 原样保留 | 2 | 0 | 2 |
| [01 · RAG 与 Agent 检索：检索方法与证据验证](/agent-systems/s01_rag_retrieval.html) | 已补充/修订 | 7 | 3 | 4 |
| [02 · Agent 规划、搜索与推理预算](/agent-systems/s02_planning_compute.html) | 已补充/修订 | 7 | 4 | 3 |
| [03 · Agent信任边界、权限与安全评测](/agent-systems/s03_trust_safety.html) | 原样保留 | 6 | 2 | 4 |
| [LLM 推理与部署：调度、加速与成本评估](/llm-serving/) | 已补充/修订 | 2 | 1 | 1 |
| [01 · LLM请求调度与缓存生命周期](/llm-serving/s01_runtime_scheduling.html) | 已补充/修订 | 7 | 5 | 2 |
| [02 · 推理加速：并行、量化与投机解码](/llm-serving/s02_parallel_quantization.html) | 已补充/修订 | 6 | 3 | 3 |
| [03 · LLM 服务容量、延迟与任务成本](/llm-serving/s03_capacity_cost.html) | 已补充/修订 | 7 | 2 | 5 |
| [LLM 后训练：SFT、RL、OPD 与 Agent 训练系统](/llm-posttraining/) | 已补充/修订 | 4 | 2 | 2 |
| [01 · SFT、RFT 与偏好优化：方法及训练流程](/llm-posttraining/s01_supervision_preference.html) | 已补充/修订 | 9 | 8 | 1 |
| [02 · RL 目标、主流算法与训练偏差](/llm-posttraining/s02_rl_algorithms.html) | 已补充/修订 | 8 | 5 | 3 |
| [03 · OPD、多教师与自蒸馏](/llm-posttraining/s03_opd_self_distillation.html) | 已补充/修订 | 12 | 10 | 2 |
| [04 · RL 环境与奖励：过程监督和多步信用分配](/llm-posttraining/s04_environment_reward_credit.html) | 已补充/修订 | 10 | 7 | 3 |
| [05 · 后训练框架：分布式执行、异步更新与训练偏差](/llm-posttraining/s05_frameworks_async.html) | 已补充/修订 | 10 | 10 | 0 |
| [06 · Agent 后训练案例：代码、科学分析与 GUI 操作](/llm-posttraining/s06_task_cases_experiments.html) | 已补充/修订 | 10 | 4 | 6 |
| [05 · 训练方法与系统：参数高效微调、优化器与集群设计](/llm-training-lifecycle/s05_training_methods_systems.html) | 已补充/修订 | 8 | 5 | 3 |
| [02 · 科学 Agent 任务设计：数据、分析要求与验收](/agent-data-benchmarks/s03_scientific_task_family.html) | 已补充/修订 | 9 | 2 | 7 |
| [03 · 科学 Agent 训练方案：实验对照、集群配置与成本](/agent-data-benchmarks/s04_cluster_training_evaluation.html) | 已补充/修订 | 8 | 4 | 4 |
| [LLM 架构：Transformer 基础与前沿模型设计](/llm-architecture/) | 已补充/修订 | 2 | 1 | 1 |
| [01 · Transformer 基础：模型结构、前向计算与训练目标](/llm-architecture/s01_transformer_foundations.html) | 已补充/修订 | 7 | 6 | 1 |
| [02 · Attention、位置编码与 KV 缓存](/llm-architecture/s02_attention_position_cache.html) | 已补充/修订 | 7 | 6 | 1 |
| [03 · FFN、MoE 与专家通信](/llm-architecture/s03_ffn_moe_routing.html) | 已补充/修订 | 8 | 4 | 4 |
| [04 · 残差、归一化与稳定性](/llm-architecture/s04_residual_norm_stability.html) | 已补充/修订 | 6 | 3 | 3 |
| [05 · 线性 Attention、状态空间与混合架构](/llm-architecture/s05_hybrid_architectures.html) | 已补充/修订 | 7 | 4 | 3 |
| [06 · 前沿模型比较与设计取舍](/llm-architecture/s06_model_comparison.html) | 已补充/修订 | 7 | 3 | 4 |
| [Agent 任务合成与评测：数据构建、任务设计与基准选择](/agent-data-benchmarks/) | 已补充/修订 | 2 | 1 | 1 |
| [01 · 可执行任务合成：环境、验证、轨迹与训练](/agent-data-benchmarks/s01_task_synthesis.html) | 已补充/修订 | 13 | 6 | 7 |
| [04 · Agent 评测基准：能力覆盖与指标解读](/agent-data-benchmarks/s02_benchmark_map.html) | 已补充/修订 | 21 | 17 | 4 |
| [LLM 研究地图：数据、Agent RL、架构与推理](/llm-research-map-2026/) | 已补充/修订 | 4 | 2 | 2 |
| [01 · Agent 数据与 benchmark：合成、Harbor 与审计](/llm-research-map-2026/s01_agent_data_bench.html) | 已补充/修订 | 7 | 5 | 2 |
| [02 · Agentic RL：训练目标、信用分配与异步更新](/llm-research-map-2026/s02_agentic_rl.html) | 已补充/修订 | 9 | 8 | 1 |
| [04 · DeepSeek V4.1 架构：注意力机制、低精度与缓存](/llm-research-map-2026/s03_base_architecture.html) | 已补充/修订 | 14 | 9 | 5 |
| [06 · 扩散模型辅助的投机解码：方法比较与推理成本](/llm-research-map-2026/s04_inference_diffusion.html) | 已补充/修订 | 6 | 4 | 2 |
| [07 · GUI、科学 Agent、Skills 与持续学习](/llm-research-map-2026/s05_agent_frontiers.html) | 已补充/修订 | 7 | 5 | 2 |
| [03 · 前沿模型架构比较：注意力、专家与混合设计](/llm-research-map-2026/s06_architecture_landscape.html) | 已补充/修订 | 16 | 13 | 3 |
| [05 · 架构与训练机制：残差、专家、优化器与递归计算](/llm-research-map-2026/s07_architecture_training.html) | 已补充/修订 | 14 | 11 | 3 |
| [LLM 训练全链路：从预训练到 Agent RL](/llm-training-lifecycle/) | 已补充/修订 | 5 | 3 | 2 |
| [01 · 预训练：数据、训练目标与基础模型](/llm-training-lifecycle/s01_pretraining.html) | 已补充/修订 | 8 | 5 | 3 |
| [02 · CPT 与 Agent Midtraining：配方、证据和数据](/llm-training-lifecycle/s02_midtraining.html) | 已补充/修订 | 8 | 5 | 3 |
| [03 · 后训练方法概览：SFT、RFT、偏好优化与蒸馏](/llm-training-lifecycle/s03_sft_rft.html) | 已补充/修订 | 11 | 7 | 4 |
| [04 · RL、Agent 训练系统与 Harbor 评测](/llm-training-lifecycle/s04_rl_evaluation.html) | 已补充/修订 | 11 | 4 | 7 |
| [LLM Frontier · 滚动追踪](/llm-frontier-2026.html) | 已补充/修订 | 25 | 20 | 5 |
| [Agentic RL 全景指南](/agentic-rl-guide.html) | 已补充/修订 | 36 | 29 | 7 |
| [扩散语言模型前沿调研](/dlm-survey/) | 已补充/修订 | 2 | 1 | 1 |
| [Transformer Decoder：前向计算与张量维度](/transformer-decoder-flow.html) | 已补充/修订 | 21 | 20 | 1 |
| [强化学习面试速查手册](/rl-interview-guide.html) | 已补充/修订 | 68 | 58 | 10 |
| [Agent Harness 深度解析](/agent-harness-guide.html) | 已补充/修订 | 54 | 22 | 32 |
| [分布式训练指南](/distributed-training-guide.html) | 已补充/修订 | 35 | 27 | 8 |
| [LLM 算法岗面试题库](/llm-interview-bank.html) | 已补充/修订 | 21 | 17 | 4 |
| [VLM 核心知识与面试问答](/vlm-knowledge-interview.html) | 已补充/修订 | 33 | 26 | 7 |
| [强化学习面试速查手册（历史版本）](/legacy/rl-interview-guide.html) | 原样保留 | 56 | 0 | 56 |
| [11 · DDPM：从变分推断到噪声预测](/dlm-survey/s00a_ddpm.html) | 已补充/修订 | 7 | 7 | 0 |
| [12 · 连续时间生成模型：ODE、SDE 与 Flow Matching](/dlm-survey/s00b_flow_sde.html) | 已补充/修订 | 36 | 35 | 1 |
| [01 · 扩散语言模型概述与主要路线](/dlm-survey/s01_overview.html) | 已补充/修订 | 6 | 2 | 4 |
| [03 · 离散空间扩散 (Discrete Diffusion)](/dlm-survey/s02_discrete.html) | 已补充/修订 | 12 | 11 | 1 |
| [04 · 块扩散与半自回归 (Block / Semi-AR)](/dlm-survey/s03_block.html) | 已补充/修订 | 11 | 10 | 1 |
| [05 · 连续隐空间扩散 (Continuous DLLM)](/dlm-survey/s04_continuous.html) | 已补充/修订 | 10 | 9 | 1 |
| [02 · 扩散模型的预测目标与参数化比较](/dlm-survey/s05_paradigms.html) | 已补充/修订 | 6 | 5 | 1 |
| [06 · DLM Scaling Laws 与 AR 对比](/dlm-survey/s06_scaling.html) | 已补充/修订 | 9 | 7 | 2 |
| [07 · DLM 投机解码：DFlash 与 MTP 比较](/dlm-survey/s07_speculative.html) | 已补充/修订 | 8 | 5 | 3 |
| [08 · ELBO 问题与 RL 训练 (SPG / GDSD)](/dlm-survey/s08_elbo_rl.html) | 已补充/修订 | 16 | 16 | 0 |
| [14 · 商业落地现状与行业实践](/dlm-survey/s09_commercial.html) | 已补充/修订 | 9 | 7 | 2 |
| [09 · 扩散语言模型方法比较与研究方向](/dlm-survey/s10_comparison.html) | 已补充/修订 | 6 | 4 | 2 |
| [10 · Looped Transformer 与 Latent Reasoning](/dlm-survey/s11_loop_transformer.html) | 已补充/修订 | 13 | 12 | 1 |
| [13 · VAE 原理、发展脉络与主要变体](/dlm-survey/s12_vae.html) | 已补充/修订 | 11 | 9 | 2 |
| [Harbor 评测体系与研究进展](/harbor-framework-guide/) | 已补充/修订 | 33 | 28 | 5 |

表内“有就近链接”包括官方资料、原论文及本页参考文献锚点；并不保证每个结论都已被该来源支持。无链接片段中有目录、父标题、自拟实验和检查题，不能全部判为缺论文。逐节实际链接与改前状态保存在 [JSON 清单](citation-audit-20261114.json)。

## 外部章节检查

| 页面 | 当前正文出处链接 | 处理 |
| --- | ---: | --- |
| [llm-study-notes/01-tokenization](https://stein-wang0226.github.io/llm-study-notes/01-tokenization.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [llm-study-notes/02-ngram-lm](https://stein-wang0226.github.io/llm-study-notes/02-ngram-lm.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [llm-study-notes/03-embeddings](https://stein-wang0226.github.io/llm-study-notes/03-embeddings.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [llm-study-notes/04-neural-lm](https://stein-wang0226.github.io/llm-study-notes/04-neural-lm.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [llm-study-notes/05-transformer](https://stein-wang0226.github.io/llm-study-notes/05-transformer.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [llm-study-notes/06-gpt](https://stein-wang0226.github.io/llm-study-notes/06-gpt.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [llm-study-notes/07-bert-benchmarks](https://stein-wang0226.github.io/llm-study-notes/07-bert-benchmarks.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [llm-study-notes/08-sft-rm-ppo](https://stein-wang0226.github.io/llm-study-notes/08-sft-rm-ppo.html) | 6 | 有链接，逐项支持关系仍需核验 |
| [mllm-interview-notes/01-transformer](https://stein-wang0226.github.io/mllm-interview-notes/01-transformer.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [mllm-interview-notes/02-pretrained-models](https://stein-wang0226.github.io/mllm-interview-notes/02-pretrained-models.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [mllm-interview-notes/03-llm-architecture](https://stein-wang0226.github.io/mllm-interview-notes/03-llm-architecture.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [mllm-interview-notes/04-training](https://stein-wang0226.github.io/mllm-interview-notes/04-training.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [mllm-interview-notes/05-multimodal](https://stein-wang0226.github.io/mllm-interview-notes/05-multimodal.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [mllm-interview-notes/06-practice](https://stein-wang0226.github.io/mllm-interview-notes/06-practice.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [mllm-interview-notes/09-interview-qa](https://stein-wang0226.github.io/mllm-interview-notes/09-interview-qa.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [mllm-interview-notes/10-inference-system](https://stein-wang0226.github.io/mllm-interview-notes/10-inference-system.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [mllm-interview-notes/11-agent-rag](https://stein-wang0226.github.io/mllm-interview-notes/11-agent-rag.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [mllm-interview-notes/12-training-infra](https://stein-wang0226.github.io/mllm-interview-notes/12-training-infra.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [mllm-interview-notes/rl-interview-guide](https://stein-wang0226.github.io/mllm-interview-notes/rl-interview-guide.html) | 0 | 缺口已记录，独立仓库待补齐 |
| [mllm-interview-notes/vlm-knowledge-interview](https://stein-wang0226.github.io/mllm-interview-notes/vlm-knowledge-interview.html) | 0 | 缺口已记录，独立仓库待补齐 |

## 逐节定位

有链接的片段可点击原论文/资料；无就近链接的片段保留明确状态。章节片段可能继承相邻段落来源，清单不作未经人工核验的自动合格判断。

### Agent 系统：检索、规划与安全

源文件：`content/series/agent-systems/index.html`

- [让行动有证据、有预算、有权限](/agent-systems/#purpose)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [贯穿案例：RNA-seq分析怎样形成可靠交付](/agent-systems/#case)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 01 · RAG 与 Agent 检索：检索方法与证据验证

源文件：`content/series/agent-systems/s01_rag_retrieval.html`

- [RAG的输出应该是一组可追溯的证据](/agent-systems/s01_rag_retrieval.html#overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [知识库、会话摘要与长期memory保存不同对象](/agent-systems/s01_rag_retrieval.html#objects)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [索引之前：版本、权限与语义边界](/agent-systems/s01_rag_retrieval.html#ingestion)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [BM25、dense、融合与rerank分别解决什么](/agent-systems/s01_rag_retrieval.html#retrieval)：[BM25](https://www.nowpublishers.com/article/Details/INR-019)；[RRF](https://doi.org/10.1145/1571941.1572114)；[e8234e5](https://github.com/facebookresearch/faiss/blob/e8234e563f1ecef5f036e83c3cfee366d3f1fbca/tutorial/python/1-Flat.py)；[[1]](/agent-systems/s01_rag_retrieval.html#ref-rag)；[[2]](/agent-systems/s01_rag_retrieval.html#ref-practices)
- [Agentic RAG：检索是可学习的行动](/agent-systems/s01_rag_retrieval.html#agentic)：[PPO](https://arxiv.org/abs/1707.06347)；[RAG](https://arxiv.org/abs/2005.11401)；[Self-RAG](https://arxiv.org/abs/2310.11511)；[REINFORCE](https://doi.org/10.1007/BF00992696)；[Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511v1)；[Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning](https://arxiv.org/abs/2503.09516v5)；[Agentic-R: Learning to Retrieve for Agentic Search](https://arxiv.org/abs/2601.11888v1)；[How to Train Your Deep Research Agent? Prompt, Reward, and Policy Optimization in Search-R1](https://arxiv.org/abs/2602.19526v1)；[PROGRESS: Coverage-guided RL to Train Search-augmented LLM Agent](https://arxiv.org/abs/2608.00969v1)；[2310.11511v1](https://arxiv.org/abs/2310.11511v1)；[2503.09516v5](https://arxiv.org/abs/2503.09516v5)；[2601.11888v1](https://arxiv.org/abs/2601.11888v1)；[2602.19526v1](https://arxiv.org/abs/2602.19526v1)；[2608.00969v1](https://arxiv.org/abs/2608.00969v1)；[[4–7]](/agent-systems/s01_rag_retrieval.html#ref-search)
- [分别评估检索、生成和完整任务](/agent-systems/s01_rag_retrieval.html#evaluation)：[RAGAS](https://arxiv.org/abs/2309.15217)；[BM25](https://www.nowpublishers.com/article/Details/INR-019)
- [理解检查](/agent-systems/s01_rag_retrieval.html#self-check)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 02 · Agent 规划、搜索与推理预算

源文件：`content/series/agent-systems/s02_planning_compute.html`

- [规划是选择下一步，搜索是分配备选路径的计算](/agent-systems/s02_planning_compute.html#overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [ReAct、计划执行与反思的分工](/agent-systems/s02_planning_compute.html#strategies)：[ReAct](https://arxiv.org/abs/2210.03629)；[Reflexion](https://arxiv.org/abs/2303.11366)；[[1–2]](/agent-systems/s02_planning_compute.html#ref-react)
- [BoN、beam与MCTS：候选、评分与展开对象不同](/agent-systems/s02_planning_compute.html#search)：[Tree of Thoughts](https://arxiv.org/abs/2305.10601)；[Process supervision](https://arxiv.org/abs/2305.20050)；[MCTS / UCT](https://www.cs.utexas.edu/~shivaram/readings/b2hd-KocsisSzepesvari2006.html)；[[3]](/agent-systems/s02_planning_compute.html#ref-tot)
- [过程验证、结果验证与自评分](/agent-systems/s02_planning_compute.html#verification)：[Process supervision](https://arxiv.org/abs/2305.20050)；[[4]](/agent-systems/s02_planning_compute.html#ref-ttc)
- [环境分支和恢复：不能只复制对话](/agent-systems/s02_planning_compute.html#environment)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [预算、停止与工业rollout容量](/agent-systems/s02_planning_compute.html#budget)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [同预算研究方案](/agent-systems/s02_planning_compute.html#evaluation)：[ReAct](https://arxiv.org/abs/2210.03629)；[Process supervision](https://arxiv.org/abs/2305.20050)

### 03 · Agent信任边界、权限与安全评测

源文件：`content/series/agent-systems/s03_trust_safety.html`

- [模型提出动作，系统决定是否执行](/agent-systems/s03_trust_safety.html#overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [先确定攻击者控制什么](/agent-systems/s03_trust_safety.html#threat-model)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [提示、检测、权限与隔离各自能保证什么](/agent-systems/s03_trust_safety.html#isolation)：[[1]](/agent-systems/s03_trust_safety.html#ref-patterns)
- [科学任务要求、独立验证与权限控制](/agent-systems/s03_trust_safety.html#reading-section-4)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [安全评测同时报告任务效用与攻击成功](/agent-systems/s03_trust_safety.html#evaluating)：[[2]](/agent-systems/s03_trust_safety.html#ref-dojo)
- [理解检查与后续](/agent-systems/s03_trust_safety.html#self-check)：无就近出处链接；需结合父节/目录/自拟示例判断。

### LLM 推理与部署：调度、加速与成本评估

源文件：`content/series/llm-serving/index.html`

- [把结构收益转成可测量的服务结果](/llm-serving/#purpose)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [连接训练与Agent执行](/llm-serving/#connections)：[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[vLLM official docs](https://docs.vllm.ai/en/latest/)

### 01 · LLM请求调度与缓存生命周期

源文件：`content/series/llm-serving/s01_runtime_scheduling.html`

- [每次调度分配的是token计算与状态空间](/llm-serving/s01_runtime_scheduling.html#overview)：[PagedAttention](https://arxiv.org/abs/2309.06180)
- [Prefill 与 decode 的计算负载不同](/llm-serving/s01_runtime_scheduling.html#reading-section-2)：[RAG](https://arxiv.org/abs/2005.11401)
- [PagedAttention解决物理存储，数学仍读取逻辑历史](/llm-serving/s01_runtime_scheduling.html#paging)：[FlashAttention](https://arxiv.org/abs/2205.14135)；[PagedAttention](https://arxiv.org/abs/2309.06180)；[[1]](/llm-serving/s01_runtime_scheduling.html#ref-paged)
- [Prefix复用与RadixAttention](/llm-serving/s01_runtime_scheduling.html#prefix)：[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[[2]](/llm-serving/s01_runtime_scheduling.html#ref-sglang)；[[3]](/llm-serving/s01_runtime_scheduling.html#ref-code)；[匹配L364](https://github.com/sgl-project/sglang/blob/297e54fd105e974cdf401e5b4d20253a22c16f90/python/sglang/srt/mem_cache/radix_cache.py#L364)；[回收与引用L552–610](https://github.com/sgl-project/sglang/blob/297e54fd105e974cdf401e5b4d20253a22c16f90/python/sglang/srt/mem_cache/radix_cache.py#L552-L610)
- [vLLM V1：统一按进度和token预算调度](/llm-serving/s01_runtime_scheduling.html#implementation)：[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[scheduler](https://github.com/vllm-project/vllm/blob/5df63a7203cdb9328d824a27b682e77c7b9928be/vllm/v1/core/sched/scheduler.py#L591-L825)；[KV manager](https://github.com/vllm-project/vllm/blob/5df63a7203cdb9328d824a27b682e77c7b9928be/vllm/v1/core/kv_cache_manager.py#L264)
- [长短请求、工具暂停与混合状态](/llm-serving/s01_runtime_scheduling.html#mixed)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [调度对照与理解检查](/llm-serving/s01_runtime_scheduling.html#evaluation)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 02 · 推理加速：并行、量化与投机解码

源文件：`content/series/llm-serving/s02_parallel_quantization.html`

- [先说明切分和压缩什么，再讨论加速](/llm-serving/s02_parallel_quantization.html#overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [TP、服务副本和EP不能混乘](/llm-serving/s02_parallel_quantization.html#parallel)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Prefill/decode分离：干扰减少，状态传输增加](/llm-serving/s02_parallel_quantization.html#disaggregation)：[DistServe](https://arxiv.org/abs/2401.09670)；[[1]](/llm-serving/s02_parallel_quantization.html#ref-distserve)
- [量化必须写对象、格式和计算dtype](/llm-serving/s02_parallel_quantization.html#precision)：[GPTQ](https://arxiv.org/abs/2210.17323)；[AWQ](https://arxiv.org/abs/2306.00978)；[QLoRA](https://arxiv.org/abs/2305.14314)；[[2–4]](/llm-serving/s02_parallel_quantization.html#ref-quant)
- [投机解码的精确性取决于验证协议](/llm-serving/s02_parallel_quantization.html#speculation)：[Speculative Sampling](https://arxiv.org/abs/2302.01318)；[Speculative Decoding](https://arxiv.org/abs/2211.17192)；[[5]](/llm-serving/s02_parallel_quantization.html#ref-spec)
- [工业服务方案和待执行对照](/llm-serving/s02_parallel_quantization.html#plans)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 03 · LLM 服务容量、延迟与任务成本

源文件：`content/series/llm-serving/s03_capacity_cost.html`

- [从服务容量到每个成功任务的总成本](/llm-serving/s03_capacity_cost.html#reading-section-1)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [按对象建立显存账本](/llm-serving/s03_capacity_cost.html#ledger)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [70B、TP4、32K历史的可复算例子](/llm-serving/s03_capacity_cost.html#example)：[来源](/llm-serving/s03_capacity_cost.html#sources)
- [服务指标的边界和分母](/llm-serving/s03_capacity_cost.html#metrics)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [从服务容量到长程Agent rollout](/llm-serving/s03_capacity_cost.html#rollout)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [每个成功任务的成本：计入失败尝试和各类资源](/llm-serving/s03_capacity_cost.html#reading-section-6)：[PPO](https://arxiv.org/abs/1707.06347)
- [可下载的测量协议](/llm-serving/s03_capacity_cost.html#protocol)：无就近出处链接；需结合父节/目录/自拟示例判断。

### LLM 后训练：SFT、RL、OPD 与 Agent 训练系统

源文件：`content/series/llm-posttraining/index.html`

- [后训练的核心：在什么状态上，用什么信号，更新什么行为](/llm-posttraining/#overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [先修、产物与下一步](/llm-posttraining/)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [这轮调研最值得保留的判断](/llm-posttraining/#findings)：[Process supervision](https://arxiv.org/abs/2305.20050)；[[30]](/llm-posttraining/#ref-30)；[[27]](/llm-posttraining/#ref-27)；[[34]](/llm-posttraining/#ref-34)；[[35]](/llm-posttraining/#ref-35)；[[32]](/llm-posttraining/#ref-32)；[[38]](/llm-posttraining/#ref-38)；[[39]](/llm-posttraining/#ref-39)；[[25]](/llm-posttraining/#ref-25)；[[51]](/llm-posttraining/#ref-51)；[[52]](/llm-posttraining/#ref-52)；[[24]](/llm-posttraining/#ref-24)；[[26]](/llm-posttraining/#ref-26)；[[36]](/llm-posttraining/#ref-36)
- [资料与可复核口径](/llm-posttraining/#downloads)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)

### 01 · SFT、RFT 与偏好优化：方法及训练流程

源文件：`content/series/llm-posttraining/s01_supervision_preference.html`

- [先分开四条轴：数据、反馈、目标与参数更新方式](/llm-posttraining/s01_supervision_preference.html#taxonomy)：[LoRA](https://arxiv.org/abs/2106.09685)；[DPO](https://arxiv.org/abs/2305.18290)；[[17]](index.html#ref-17)；[[18]](index.html#ref-18)
- [SFT：目标 token、条件历史和样本权重](/llm-posttraining/s01_supervision_preference.html#sft-objective)：[Transformer](https://arxiv.org/abs/1706.03762)
- [实现检查：模板、打包和截断](/llm-posttraining/s01_supervision_preference.html#sft-objective)：[TRL](https://huggingface.co/docs/trl/index)；[[49]](index.html#ref-49)
- [恢复训练：保留学生失败历史，监督可靠纠正](/llm-posttraining/s01_supervision_preference.html#recovery)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[[16]](index.html#ref-16)；[[22]](index.html#ref-22)
- [拒绝采样 RFT：把搜索成本与数据偏移算进去](/llm-posttraining/s01_supervision_preference.html#rejection)：[[18]](index.html#ref-18)
- [偏好优化：从 DPO 到无需成对标签的 KTO](/llm-posttraining/s01_supervision_preference.html#preference)：[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[[12]](index.html#ref-12)；[[13]](index.html#ref-13)；[[14]](index.html#ref-14)；[[15]](index.html#ref-15)
- [强化 RFT：grader 必须对应任务意义](/llm-posttraining/s01_supervision_preference.html#reinforcement-rft)：[PPO](https://arxiv.org/abs/1707.06347)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[[17]](index.html#ref-17)
- [实际后训练流程：不同数据与方法如何组合](/llm-posttraining/s01_supervision_preference.html#reading-section-8)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[[18]](index.html#ref-18)；[[19]](index.html#ref-19)；[[20]](index.html#ref-20)；[[21]](index.html#ref-21)；[[22]](index.html#ref-22)；[[23]](index.html#ref-23)；[[24]](index.html#ref-24)；[[25]](index.html#ref-25)；[[26]](index.html#ref-26)；[[27]](index.html#ref-27)
- [进入 RL 或 OPD 前应交付什么](/llm-posttraining/s01_supervision_preference.html#handoff)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 02 · RL 目标、主流算法与训练偏差

源文件：`content/series/llm-posttraining/s02_rl_algorithms.html`

- [从最终成败到动作梯度，中间隔着信用分配](/llm-posttraining/s02_rl_algorithms.html#policy-gradient)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [PPO 与 GAE：学习一个状态价值来降低方差](/llm-posttraining/s02_rl_algorithms.html#ppo-gae)：[PPO](https://arxiv.org/abs/1707.06347)；[GAE](https://arxiv.org/abs/1506.02438)；[[1]](index.html#ref-1)；[[2]](index.html#ref-2)
- [RLOO 与 GRPO：用同题候选代替 learned baseline](/llm-posttraining/s02_rl_algorithms.html#rloo-grpo)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[[3]](index.html#ref-3)；[[4]](index.html#ref-4)
- [异质数据：标准化不能保证每个任务都有学习机会](/llm-posttraining/s02_rl_algorithms.html#rloo-grpo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [DAPO、Dr. GRPO：归一化与数据准入也是算法的一部分](/llm-posttraining/s02_rl_algorithms.html#normalization)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[TRL](https://huggingface.co/docs/trl/index)；[DAPO](https://arxiv.org/abs/2503.14476)；[Dr. GRPO](https://arxiv.org/abs/2503.20783)；[[5]](index.html#ref-5)；[[6]](index.html#ref-6)；[[50]](index.html#ref-50)
- [GSPO、CISPO、Soft SAPO：控制更新的对象不同](/llm-posttraining/s02_rl_algorithms.html#ratio-methods)：[PPO](https://arxiv.org/abs/1707.06347)；[GSPO](https://arxiv.org/abs/2507.18071)；[CISPO / MiniMax-M1](https://arxiv.org/abs/2506.13585v1)；[[7]](index.html#ref-7)；[[8]](index.html#ref-8)；[[9]](index.html#ref-9)
- [单轨迹长程训练：另外一种 SAPO，以及 SAO](/llm-posttraining/s02_rl_algorithms.html#single-rollout)：[GAE](https://arxiv.org/abs/1506.02438)；[[10]](index.html#ref-10)；[[11]](index.html#ref-11)；[[44]](index.html#ref-44)
- [代码修复案例：先定位信号问题，再决定改什么](/llm-posttraining/s02_rl_algorithms.html#case-diagnosis)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 03 · OPD、多教师与自蒸馏

源文件：`content/series/llm-posttraining/s03_opd_self_distillation.html`

- [OPD 为什么需要学生自己走一遍任务](/llm-posttraining/s03_opd_self_distillation.html#why-on-policy)：[[28]](index.html#ref-28)；[[29]](index.html#ref-29)；[[30]](index.html#ref-30)
- [完整词表 reverse-KL：每个 prefix 的局部梯度](/llm-posttraining/s03_opd_self_distillation.html#full-vocabulary)：[[33]](index.html#ref-33)
- [采样 token 的蒸馏信号：数值估计和正确梯度是两件事](/llm-posttraining/s03_opd_self_distillation.html#sampled-gradient)：[[30]](index.html#ref-30)
- [完整词表、top-k、sampled-token 的信息与成本](/llm-posttraining/s03_opd_self_distillation.html#sampled-gradient)：[[60]](index.html#ref-60)
- [工业多教师：DeepSeek、Nemotron 与 MiMo 的选择不同](/llm-posttraining/s03_opd_self_distillation.html#industry-mopd)：[MOPD](https://arxiv.org/abs/2606.30406v1)；[IM-MOPD](https://arxiv.org/abs/2609.34745)；[[24]](index.html#ref-24)；[[25]](index.html#ref-25)；[[26]](index.html#ref-26)；[[66]](index.html#ref-66)
- [MOPD2：增加前缀覆盖，不把所有探索留给自主长 rollout](/llm-posttraining/s03_opd_self_distillation.html#mopd2)：[[27]](index.html#ref-27)
- [自蒸馏：同一模型也能通过更充分的信息当教师](/llm-posttraining/s03_opd_self_distillation.html#self-distillation)：[[31]](index.html#ref-31)；[[32]](index.html#ref-32)；[[33]](index.html#ref-33)
- [Guided-OPD 与 TISD：主动改变学生访问的轨迹](/llm-posttraining/s03_opd_self_distillation.html#guided-intervention)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Guided-OPD：按回合渐退教师接管](/llm-posttraining/s03_opd_self_distillation.html#guided-intervention)：[[34]](index.html#ref-34)
- [TISD：在失败轨迹中找到分支点，再让学生重新探索](/llm-posttraining/s03_opd_self_distillation.html#guided-intervention)：[[35]](index.html#ref-35)
- [OPDArena：目标能力增加，仍需检查能力保留](/llm-posttraining/s03_opd_self_distillation.html#forgetting)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[[36]](index.html#ref-36)
- [把 OPD 放进代码修复：一个可比较的训练设计](/llm-posttraining/s03_opd_self_distillation.html#recipe)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 04 · RL 环境与奖励：过程监督和多步信用分配

源文件：`content/series/llm-posttraining/s04_environment_reward_credit.html`

- [RL 环境是任务状态机，也是训练分布的一部分](/llm-posttraining/s04_environment_reward_credit.html#environment)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Harbor：把 Agent 工作区与 verifier 分开](/llm-posttraining/s04_environment_reward_credit.html#harbor)：[[53]](index.html#ref-53)；[[54]](index.html#ref-54)
- [五类反馈：名称相近，预测对象不同](/llm-posttraining/s04_environment_reward_credit.html#signal-types)：[Process supervision](https://arxiv.org/abs/2305.20050)
- [过程监督：从 PRM800k 到标注、选择与训练的分歧](/llm-posttraining/s04_environment_reward_credit.html#prm)：[Process supervision](https://arxiv.org/abs/2305.20050)；[[37]](index.html#ref-37)；[[38]](index.html#ref-38)
- [PURE 与 Cliff：稠密奖励也可能强化坏过程](/llm-posttraining/s04_environment_reward_credit.html#pure-cliff)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [PURE：求和会奖励重复“正确步骤”](/llm-posttraining/s04_environment_reward_credit.html#pure-cliff)：[[39]](index.html#ref-39)
- [Cliff：识别首个 pitfall 边界](/llm-posttraining/s04_environment_reward_credit.html#pure-cliff)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[[40]](index.html#ref-40)
- [多步信用分配：重复状态、子任务与知识条件基线](/llm-posttraining/s04_environment_reward_credit.html#reading-section-8)：[GAE](https://arxiv.org/abs/1506.02438)；[GiGPO](https://arxiv.org/abs/2505.10978v3)；[[41]](index.html#ref-41)；[[42]](index.html#ref-42)；[[43]](index.html#ref-43)；[[10]](index.html#ref-10)；[[11]](index.html#ref-11)
- [MiMo GAR：同样通过的代码路径，质量仍有差别](/llm-posttraining/s04_environment_reward_credit.html#gar)：[[27]](index.html#ref-27)
- [三个任务的奖励漏洞与过程检查](/llm-posttraining/s04_environment_reward_credit.html#cases)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 05 · 后训练框架：分布式执行、异步更新与训练偏差

源文件：`content/series/llm-posttraining/s05_frameworks_async.html`

- [后训练是多个服务的循环，不只是一次 backward](/llm-posttraining/s05_frameworks_async.html#roles)：[ZeRO](https://arxiv.org/abs/1910.02054)；[FSDP](https://arxiv.org/abs/2304.11277)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)
- [框架地图：按接入方式、后端和版本边界选择](/llm-posttraining/s05_frameworks_async.html#framework-map)：[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[ZeRO](https://arxiv.org/abs/1910.02054)；[FSDP](https://arxiv.org/abs/2304.11277)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[REINFORCE](https://doi.org/10.1007/BF00992696)；[PyTorch FSDP2](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[verl](https://verl.readthedocs.io/en/latest/)；[ROLL](https://github.com/alibaba/ROLL)；[Ray](https://docs.ray.io/en/latest/)；[OpenRLHF](https://github.com/OpenRLHF/OpenRLHF)；[TRL](https://huggingface.co/docs/trl/index)；[MOPD](https://arxiv.org/abs/2606.30406v1)；[IM-MOPD](https://arxiv.org/abs/2609.34745)；[AReaL](https://arxiv.org/abs/2505.24298v5)；[Agent Lightning](https://arxiv.org/abs/2508.03680)；[[49]](index.html#ref-49)；[[50]](index.html#ref-50)；[[65]](index.html#ref-65)；[[58]](index.html#ref-58)；[[56]](index.html#ref-56)；[[57]](index.html#ref-57)；[[59]](index.html#ref-59)；[[60]](index.html#ref-60)；[[61]](index.html#ref-61)；[[62]](index.html#ref-62)；[[63]](index.html#ref-63)；[[47]](index.html#ref-47)；[[64]](index.html#ref-64)
- [同步、解耦、完全异步：吞吐和新鲜度的取舍](/llm-posttraining/s05_frameworks_async.html#async)：[AReaL](https://arxiv.org/abs/2505.24298v5)；[[45]](index.html#ref-45)；[[46]](index.html#ref-46)
- [verl 的 fully async recipe](/llm-posttraining/s05_frameworks_async.html#async)：[verl](https://verl.readthedocs.io/en/latest/)；[[51]](index.html#ref-51)
- [三类偏移：策略版本、数值实现、完成顺序](/llm-posttraining/s05_frameworks_async.html#three-policy)：[verl](https://verl.readthedocs.io/en/latest/)；[[52]](index.html#ref-52)
- [完成顺序偏移不属于 token ratio](/llm-posttraining/s05_frameworks_async.html#three-policy)：[[25]](index.html#ref-25)；[[27]](index.html#ref-27)
- [Partial rollout 与上下文压缩：旧 KV 不能默认跨权重复用](/llm-posttraining/s05_frameworks_async.html#partial-rollout)：[[25]](index.html#ref-25)；[[27]](index.html#ref-27)
- [Agent Lightning v1：保存真实调用，而不是假定一条长 prompt](/llm-posttraining/s05_frameworks_async.html#partial-rollout)：[Agent Lightning](https://arxiv.org/abs/2508.03680)；[[47]](index.html#ref-47)；[[64]](index.html#ref-64)；[[48]](index.html#ref-48)
- [固定源码实例：slime 怎样把教师信号加到 advantage](/llm-posttraining/s05_frameworks_async.html#slime-opd)：[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[[55]](index.html#ref-55)
- [算力构成：教师、grader、重试和拒绝样本都计入](/llm-posttraining/s05_frameworks_async.html#compute)：[[27]](index.html#ref-27)

### 06 · Agent 后训练案例：代码、科学分析与 GUI 操作

源文件：`content/series/llm-posttraining/s06_task_cases_experiments.html`

- [把同一个任务的输入、动作、反馈与训练目标接起来](/llm-posttraining/s06_task_cases_experiments.html#status)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [案例 A：修复空输入崩溃，同时保留非空行为](/llm-posttraining/s06_task_cases_experiments.html#code-case)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [同任务怎样进入不同训练方法](/llm-posttraining/s06_task_cases_experiments.html#code-case)：[DPO](https://arxiv.org/abs/2305.18290)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[[16]](index.html#ref-16)；[[27]](index.html#ref-27)；[[30]](index.html#ref-30)
- [案例 B：Harbor 科学分析，验证设计和统计产物](/llm-posttraining/s06_task_cases_experiments.html#science-case)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [信号设计：结果、过程和特权信息各有边界](/llm-posttraining/s06_task_cases_experiments.html#science-case)：[[53]](index.html#ref-53)；[[54]](index.html#ref-54)
- [案例 C：GUI 修改指定草稿事件时间并保存](/llm-posttraining/s06_task_cases_experiments.html#gui-case)：[GiGPO](https://arxiv.org/abs/2505.10978v3)；[[34]](index.html#ref-34)；[[41]](index.html#ref-41)
- [训练轨迹契约：精确到每次模型调用和环境状态](/llm-posttraining/s06_task_cases_experiments.html#trajectory)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [待执行矩阵：先可靠 baseline，再一次改变一个关键轴](/llm-posttraining/s06_task_cases_experiments.html#experiments)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [诊断和成本：平均 reward 之外必须看到什么](/llm-posttraining/s06_task_cases_experiments.html#diagnosis-cost)：[HumanEval](https://arxiv.org/abs/2107.03374)
- [交付模型、任务协议和可追溯证据](/llm-posttraining/s06_task_cases_experiments.html#delivery)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 05 · 训练方法与系统：参数高效微调、优化器与集群设计

源文件：`content/series/llm-training-lifecycle/s05_training_methods_systems.html`

- [先选择更新对象，再分配集群](/llm-training-lifecycle/s05_training_methods_systems.html#overview)：[LoRA](https://arxiv.org/abs/2106.09685)
- [LoRA 与 QLoRA：冻结底座，仍需要反向传播](/llm-training-lifecycle/s05_training_methods_systems.html#peft)：[SwiGLU](https://arxiv.org/abs/2002.05202)；[GQA](https://arxiv.org/abs/2305.13245)；[LoRA](https://arxiv.org/abs/2106.09685)；[QLoRA](https://arxiv.org/abs/2305.14314)；[[1]](/llm-training-lifecycle/s05_training_methods_systems.html#ref-lora)；[[2]](/llm-training-lifecycle/s05_training_methods_systems.html#ref-qlora)；[scaling](https://github.com/huggingface/peft/blob/53c25fe4fdd7c6aa4b40db0560815ea570d32303/src/peft/tuners/lora/layer.py#L210-L224)；[merge](https://github.com/huggingface/peft/blob/53c25fe4fdd7c6aa4b40db0560815ea570d32303/src/peft/tuners/lora/layer.py#L629-L679)；[forward](https://github.com/huggingface/peft/blob/53c25fe4fdd7c6aa4b40db0560815ea570d32303/src/peft/tuners/lora/layer.py#L737-L781)
- [AdamW、Muon 与精度：更新规则不等于权重约束](/llm-training-lifecycle/s05_training_methods_systems.html#optimizers)：[FSDP](https://arxiv.org/abs/2304.11277)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[[3]](/llm-training-lifecycle/s05_training_methods_systems.html#ref-adamw)
- [训练诊断与恢复：保存能解释异常的状态](/llm-training-lifecycle/s05_training_methods_systems.html#stability)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [并行维度先分清逻辑对象](/llm-training-lifecycle/s05_training_methods_systems.html#parallel)：[ZeRO](https://arxiv.org/abs/1910.02054)；[FSDP](https://arxiv.org/abs/2304.11277)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[[4]](/llm-training-lifecycle/s05_training_methods_systems.html#ref-zero)；[23e00ed](https://github.com/NVIDIA/Megatron-LM/blob/23e00ed0963c35382dfe8a5a94fb3cda4d21e133/megatron/core/parallel_state.py#L647-L728)
- [两套工业规模后训练规划](/llm-training-lifecycle/s05_training_methods_systems.html#cluster)：[ZeRO](https://arxiv.org/abs/1910.02054)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[[7]](/llm-training-lifecycle/s05_training_methods_systems.html#ref-models)
- [资源重叠与数据过期的交接](/llm-training-lifecycle/s05_training_methods_systems.html#rollout)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [理解检查与下一步](/llm-training-lifecycle/s05_training_methods_systems.html#self-check)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 02 · 科学 Agent 任务设计：数据、分析要求与验收

源文件：`content/series/agent-data-benchmarks/s03_scientific_task_family.html`

- [任务难度来自科学判断，答案由冻结数据支持](/agent-data-benchmarks/s03_scientific_task_family.html#overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [GSE52778 与 airway：同一研究，输入层并不相同](/agent-data-benchmarks/s03_scientific_task_family.html#provenance)：[[1]](/agent-data-benchmarks/s03_scientific_task_family.html#ref-geo)；[[2]](/agent-data-benchmarks/s03_scientific_task_family.html#ref-airway)
- [三类任务共享研究组，但检验不同能力](/agent-data-benchmarks/s03_scientific_task_family.html#family)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [分析要求：先固定比较对象与统计单位](/agent-data-benchmarks/s03_scientific_task_family.html#reading-section-4)：[[3]](/agent-data-benchmarks/s03_scientific_task_family.html#ref-deseq)；[[4]](/agent-data-benchmarks/s03_scientific_task_family.html#ref-edger)；[[5]](/agent-data-benchmarks/s03_scientific_task_family.html#ref-ql)；[[6]](/agent-data-benchmarks/s03_scientific_task_family.html#ref-v4)
- [完整输出字段公开；数值结果保持未知](/agent-data-benchmarks/s03_scientific_task_family.html#contract)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [独立 verifier：从可解析到科学复算](/agent-data-benchmarks/s03_scientific_task_family.html#verifier)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [切分与污染：研究组是独立单位](/agent-data-benchmarks/s03_scientific_task_family.html#splits)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [轨迹把数据、Harness与训练连接起来](/agent-data-benchmarks/s03_scientific_task_family.html#trajectories)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [理解检查与研究门槛](/agent-data-benchmarks/s03_scientific_task_family.html#self-check)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 03 · 科学 Agent 训练方案：实验对照、集群配置与成本

源文件：`content/series/agent-data-benchmarks/s04_cluster_training_evaluation.html`

- [固定科学任务要求，分别评估数据、算法与系统的贡献](/agent-data-benchmarks/s04_cluster_training_evaluation.html#reading-section-1)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [两层A–E对照不要共用含糊标签](/agent-data-benchmarks/s04_cluster_training_evaluation.html#design)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)
- [异质 GRPO：难度、奖励与长度分别控制](/agent-data-benchmarks/s04_cluster_training_evaluation.html#heterogeneity)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DAPO](https://arxiv.org/abs/2503.14476)；[Dr. GRPO](https://arxiv.org/abs/2503.20783)
- [长度与动作预算：模型上下文不是免费工作区](/agent-data-benchmarks/s04_cluster_training_evaluation.html#budgets)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [128 / 1024 H100方案中的每个角色都要入账](/agent-data-benchmarks/s04_cluster_training_evaluation.html#resources)：[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[verl](https://verl.readthedocs.io/en/latest/)；[训练05](../llm-training-lifecycle/s05_training_methods_systems.html#sources)
- [质量与成本同时量，统计单位保持一致](/agent-data-benchmarks/s04_cluster_training_evaluation.html#measurement)：[HumanEval](https://arxiv.org/abs/2107.03374)
- [失败分类决定下一步改哪里](/agent-data-benchmarks/s04_cluster_training_evaluation.html#failure)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [从方案进入真实实验前的门槛](/agent-data-benchmarks/s04_cluster_training_evaluation.html#roadmap)：无就近出处链接；需结合父节/目录/自拟示例判断。

### LLM 架构：Transformer 基础与前沿模型设计

源文件：`content/series/llm-architecture/index.html`

- [先理解模型怎样计算，再理解新结构改变什么](/llm-architecture/#purpose)：[Transformer](https://arxiv.org/abs/1706.03762)；[LLM Study Notes](https://stein-wang0226.github.io/llm-study-notes/)
- [把架构放回完整链路](/llm-architecture/#connections)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 01 · Transformer 基础：模型结构、前向计算与训练目标

源文件：`content/series/llm-architecture/s01_transformer_foundations.html`

- [把一次语言预测走成可检查的数据流](/llm-architecture/s01_transformer_foundations.html#purpose)：[Transformer](https://arxiv.org/abs/1706.03762)；[[1]](index.html#ref-1)；[[8]](index.html#ref-8)
- [从 ID 到 logits：各步读写什么](/llm-architecture/s01_transformer_foundations.html#tensor-flow)：[GQA](https://arxiv.org/abs/2305.13245)；[FlashAttention](https://arxiv.org/abs/2205.14135)
- [Causal mask 决定允许使用的证据](/llm-architecture/s01_transformer_foundations.html#attention-mask)：[[1] §3.2](index.html#ref-1)
- [一个 block 如何保留旧表示并加入新信息](/llm-architecture/s01_transformer_foundations.html#block)：[[8] L268起](index.html#ref-8)
- [Teacher forcing、shift 与目标 mask](/llm-architecture/s01_transformer_foundations.html#objective)：[Transformer](https://arxiv.org/abs/1706.03762)
- [四类状态决定四种不同成本](/llm-architecture/s01_transformer_foundations.html#state)：[SwiGLU](https://arxiv.org/abs/2002.05202)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)
- [先检查不变量，再设计性能对照](/llm-architecture/s01_transformer_foundations.html#evaluation)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 02 · Attention、位置编码与 KV 缓存

源文件：`content/series/llm-architecture/s02_attention_position_cache.html`

- [历史保存、历史选择与计算实现分别优化什么](/llm-architecture/s02_attention_position_cache.html#purpose)：[GQA](https://arxiv.org/abs/2305.13245)；[MQA](https://arxiv.org/abs/1911.02150)；[FlashAttention](https://arxiv.org/abs/2205.14135)；[PagedAttention](https://arxiv.org/abs/2309.06180)
- [MHA、MQA、GQA：写入头和读取头可以不同](/llm-architecture/s02_attention_position_cache.html#head-sharing)：[RoPE](https://arxiv.org/abs/2104.09864)；[GQA](https://arxiv.org/abs/2305.13245)；[MQA](https://arxiv.org/abs/1911.02150)；[[2]](index.html#ref-2)；[[8] L159–220](index.html#ref-8)
- [从形状推导缓存字节](/llm-architecture/s02_attention_position_cache.html#kv-bytes)：[RoPE](https://arxiv.org/abs/2104.09864)
- [RoPE 让内积包含相对位移](/llm-architecture/s02_attention_position_cache.html#position)：[RoPE](https://arxiv.org/abs/2104.09864)；[[3]](index.html#ref-3)
- [局部窗口与稀疏检索改变可见历史](/llm-architecture/s02_attention_position_cache.html#local-sparse)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [FlashAttention 和 PagedAttention 的优化对象](/llm-architecture/s02_attention_position_cache.html#implementation)：[FlashAttention](https://arxiv.org/abs/2205.14135)；[PagedAttention](https://arxiv.org/abs/2309.06180)；[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[[4]](index.html#ref-4)
- [对照方案与自测](/llm-architecture/s02_attention_position_cache.html#evaluation)：[GQA](https://arxiv.org/abs/2305.13245)

### 03 · FFN、MoE 与专家通信

源文件：`content/series/llm-architecture/s03_ffn_moe_routing.html`

- [通道容量怎样变成稀疏计算](/llm-architecture/s03_ffn_moe_routing.html#purpose)：[Transformer](https://arxiv.org/abs/1706.03762)；[[1]](index.html#ref-1)；[[5]](index.html#ref-5)
- [两矩阵 FFN 与三矩阵 SwiGLU](/llm-architecture/s03_ffn_moe_routing.html#swiglu)：[SwiGLU](https://arxiv.org/abs/2002.05202)；[[8] L143–156](index.html#ref-8)
- [Router 决定 token 走向哪些专家](/llm-architecture/s03_ffn_moe_routing.html#routing)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [负载与容量既影响效率，也影响学习机会](/llm-architecture/s03_ffn_moe_routing.html#balance)：[[5] Switch](index.html#ref-5)
- [总参数、激活参数与通信分别算账](/llm-architecture/s03_ffn_moe_routing.html#parameters)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [LatentMoE 把专家工作空间缩窄](/llm-architecture/s03_ffn_moe_routing.html#latent)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [EP 与其它并行维度的组合](/llm-architecture/s03_ffn_moe_routing.html#parallel)：[Megatron-LM](https://arxiv.org/abs/1909.08053)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)
- [消融与常见失败](/llm-architecture/s03_ffn_moe_routing.html#evaluation)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 04 · 残差、归一化与稳定性

源文件：`content/series/llm-architecture/s04_residual_norm_stability.html`

- [稳定性来自一条完整数值路径](/llm-architecture/s04_residual_norm_stability.html#purpose)：[Transformer](https://arxiv.org/abs/1706.03762)
- [Pre-Norm 与 Post-Norm 的梯度路径](/llm-architecture/s04_residual_norm_stability.html#norm-position)：[LayerNorm](https://arxiv.org/abs/1607.06450)；[[6] On Layer Normalization](index.html#ref-6)
- [RMSNorm 保留均值，主要调整幅度](/llm-architecture/s04_residual_norm_stability.html#rmsnorm)：[RMSNorm](https://arxiv.org/abs/1910.07467)；[[6] RMSNorm](index.html#ref-6)；[[8] L53–67](index.html#ref-8)
- [初始化、QK 与长上下文会改变数值范围](/llm-architecture/s04_residual_norm_stability.html#scale)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [AttnRes 与 mHC 读取不同对象](/llm-architecture/s04_residual_norm_stability.html#new-residual)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [把结构、配方和故障来源拆开对照](/llm-architecture/s04_residual_norm_stability.html#evaluation)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 05 · 线性 Attention、状态空间与混合架构

源文件：`content/series/llm-architecture/s05_hybrid_architectures.html`

- [固定大小状态怎样保留不断增长的历史](/llm-architecture/s05_hybrid_architectures.html#purpose)：[[7]](index.html#ref-7)
- [外积状态把历史聚合为关联矩阵](/llm-architecture/s05_hybrid_architectures.html#linear)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [遗忘控制与定向更新解决不同问题](/llm-architecture/s05_hybrid_architectures.html#gated-delta)：[[7] GDN §2–4](index.html#ref-7)
- [Mamba 与 SSD 把状态更新组织成高效计算](/llm-architecture/s05_hybrid_architectures.html#ssm)：[[7] Mamba、SSD](index.html#ref-7)
- [混合层计划决定信息访问与状态预算](/llm-architecture/s05_hybrid_architectures.html#hybrid)：[RAG](https://arxiv.org/abs/2005.11401)
- [Agent 分支和换窗需要不同的恢复协议](/llm-architecture/s05_hybrid_architectures.html#agent-state)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [沿信息损失和真实预算设计对照](/llm-architecture/s05_hybrid_architectures.html#evaluation)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 06 · 前沿模型比较与设计取舍

源文件：`content/series/llm-architecture/s06_model_comparison.html`

- [按机制比较模型，按预算比较收益](/llm-architecture/s06_model_comparison.html#purpose)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [六条比较轴](/llm-architecture/s06_model_comparison.html#axes)：[GQA](https://arxiv.org/abs/2305.13245)；[Speculative Sampling](https://arxiv.org/abs/2302.01318)；[Speculative Decoding](https://arxiv.org/abs/2211.17192)；[Multi-Token Prediction](https://arxiv.org/abs/2404.19737)
- [公开路线与具体型号证据](/llm-architecture/s06_model_comparison.html#families)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [架构、训练和服务共同约束](/llm-architecture/s06_model_comparison.html#co-design)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [MTP、投机与 diffusion drafter 的收益边界](/llm-architecture/s06_model_comparison.html#mtp)：[Multi-Token Prediction](https://arxiv.org/abs/2404.19737)
- [面向科学 Agent 的设计分析](/llm-architecture/s06_model_comparison.html#analysis)：[Process supervision](https://arxiv.org/abs/2305.20050)；[RAG](https://arxiv.org/abs/2005.11401)
- [可解释的比较协议](/llm-architecture/s06_model_comparison.html#experiments)：无就近出处链接；需结合父节/目录/自拟示例判断。

### Agent 任务合成与评测：数据构建、任务设计与基准选择

源文件：`content/series/agent-data-benchmarks/index.html`

- [合成什么数据，才能测到真正的 Agent 能力](/agent-data-benchmarks/#overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [读之前先分清四类对象](/agent-data-benchmarks/#boundaries)：[SWE-bench](https://arxiv.org/abs/2310.06770)

### 01 · 可执行任务合成：环境、验证、轨迹与训练

源文件：`content/series/agent-data-benchmarks/s01_task_synthesis.html`

- [从“生成问题”到“生产可学习任务”](/agent-data-benchmarks/s01_task_synthesis.html#objects)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [十二条路线：改变的是来源、验收还是分布](/agent-data-benchmarks/s01_task_synthesis.html#routes)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[SWE-bench](https://arxiv.org/abs/2310.06770)；[SWE-Gym [1]](index.html#ref-1)；[R2E-Gym v1 [2]](index.html#ref-2)；[SWE-smith [3]](index.html#ref-3)；[SWE-Universe [4]](index.html#ref-4)；[daVinci-Env [5]](index.html#ref-5)；[CoderForge-Preview [6]](index.html#ref-6)；[NexForge [7]](index.html#ref-7)；[EvoSyn [8]](index.html#ref-8)；[ProgramGym [9]](index.html#ref-9)；[ScienceIDE [10]](index.html#ref-10)；[SWE-Critix [11]](index.html#ref-11)；[DeepSeek V4.1 [12]](index.html#ref-12)
- [路线的选择应由缺口决定](/agent-data-benchmarks/s01_task_synthesis.html#routes)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Harbor任务合同：让solver与verifier看到不同资源](/agent-data-benchmarks/s01_task_synthesis.html#contract)：[[20]](index.html#ref-20)；[[21]](index.html#ref-21)
- [科学任务：把专家protocol变成可观察验收](/agent-data-benchmarks/s01_task_synthesis.html#science)：[[10]](index.html#ref-10)
- [数值接近不等于科学结论成立](/agent-data-benchmarks/s01_task_synthesis.html#science)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [需求合成、闭环扩张与失败回收](/agent-data-benchmarks/s01_task_synthesis.html#industrial)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [NexForge / EvoSyn：覆盖扩张与预算调度分开](/agent-data-benchmarks/s01_task_synthesis.html#industrial)：[[7]](index.html#ref-7)；[[8]](index.html#ref-8)
- [DeepSeek V4.1：多角色生产与独立检查](/agent-data-benchmarks/s01_task_synthesis.html#industrial)：[[12]](index.html#ref-12)
- [失败轨迹可以训练critic，但标签质量仍是上限](/agent-data-benchmarks/s01_task_synthesis.html#industrial)：[[6]](index.html#ref-6)；[[11]](index.html#ref-11)
- [同一批episode，进入CPT、SFT、RL的规则不同](/agent-data-benchmarks/s01_task_synthesis.html#admission)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [与我的Harbor / GUI工作怎样对应](/agent-data-benchmarks/s01_task_synthesis.html#resume)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [待执行：一个能解释结果的最小对照](/agent-data-benchmarks/s01_task_synthesis.html#experiments)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 04 · Agent 评测基准：能力覆盖与指标解读

源文件：`content/series/agent-data-benchmarks/s02_benchmark_map.html`

- [先按能力与产物选评测，再看分数](/agent-data-benchmarks/s02_benchmark_map.html#map)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [当前版本与定位速查](/agent-data-benchmarks/s02_benchmark_map.html#versions)：[SWE-bench](https://arxiv.org/abs/2310.06770)；[SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)；[4.1.0，2026-11-03](index.html#ref-13)；[0.1.0，2026-08-26](index.html#ref-15)；[2026-06首发项目协议](index.html#ref-16)；[Hub rev.5 / 1.4](index.html#ref-19)；[1.1，2026-09修订](index.html#ref-22)；[具体split及运行日](index.html#ref-24)；[Intelligence Index 5.0.1](index.html#ref-27)
- [Terminal-Bench、Science、Challenges怎样分工](/agent-data-benchmarks/s02_benchmark_map.html#terminal)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Terminal-Bench 4.1：修复测量工具也会改变榜单](/agent-data-benchmarks/s02_benchmark_map.html#terminal)：[[14]](index.html#ref-14)；[[13]](index.html#ref-13)
- [TB Science 0.1：测专业执行，不只测科学问答](/agent-data-benchmarks/s02_benchmark_map.html#terminal)：[[15]](index.html#ref-15)
- [Challenges：长时间项目交付，先比正确性与资源](/agent-data-benchmarks/s02_benchmark_map.html#terminal)：[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[[16]](index.html#ref-16)
- [HarborIndex：困难切片与迁移一致性](/agent-data-benchmarks/s02_benchmark_map.html#harbor)：[[17]](index.html#ref-17)；[[18]](index.html#ref-18)；[[19]](index.html#ref-19)
- [DeepSWE的两个含义，以及SWE-bench家族](/agent-data-benchmarks/s02_benchmark_map.html#deepswe)：[SWE-bench](https://arxiv.org/abs/2310.06770)
- [Datacurve DeepSWE v1.1：original tasks + behavioral verifier](/agent-data-benchmarks/s02_benchmark_map.html#deepswe)：[[22]](index.html#ref-22)
- [Together / Agentica DeepSWE-Preview：RL模型 / recipe](/agent-data-benchmarks/s02_benchmark_map.html#deepswe)：[[23]](index.html#ref-23)
- [SWE-bench：真实issue基线与更严格的扩展](/agent-data-benchmarks/s02_benchmark_map.html#deepswe)：[SWE-bench](https://arxiv.org/abs/2310.06770)；[SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)；[SWE-bench Verified / Lite](index.html#ref-24)；[Multilingual / Multimodal](index.html#ref-24)；[SWE-bench Pro](index.html#ref-25)；[SWE-bench-Live](index.html#ref-26)
- [AA：综合指数怎样组合不同测量](/agent-data-benchmarks/s02_benchmark_map.html#aa)：[[27]](index.html#ref-27)
- [经典与常用评测：按测量对象快速定位](/agent-data-benchmarks/s02_benchmark_map.html#classics)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [代码：从函数到真实库调用](/agent-data-benchmarks/s02_benchmark_map.html#classics)：[HumanEval](https://arxiv.org/abs/2107.03374)；[MBPP](https://arxiv.org/abs/2108.07732)；[HumanEval](index.html#ref-28)；[MBPP](index.html#ref-29)；[EvalPlus](index.html#ref-30)；[LiveCodeBench](index.html#ref-31)；[BigCodeBench](index.html#ref-32)
- [通用Agent：工具、检索、政策与skills](/agent-data-benchmarks/s02_benchmark_map.html#classics)：[AgentBench](https://arxiv.org/abs/2308.03688)；[τ-bench](https://arxiv.org/abs/2406.12045)；[GAIA](https://arxiv.org/abs/2311.12983)；[AgentBench](index.html#ref-33)；[GAIA](index.html#ref-34)；[τ-bench / τ²-Bench](index.html#ref-35)；[SkillsBench 1.1](index.html#ref-36)
- [Web与GUI：最终状态、reset与视觉](/agent-data-benchmarks/s02_benchmark_map.html#classics)：[WebArena](https://arxiv.org/abs/2307.13854)；[VisualWebArena](https://arxiv.org/abs/2401.13649)；[OSWorld](https://arxiv.org/abs/2404.07972)；[WebArena](index.html#ref-37)；[VisualWebArena](index.html#ref-38)；[OSWorld](index.html#ref-39)；[OSWorld 2.0](index.html#ref-40)；[AndroidWorld](index.html#ref-41)
- [科学评测：问答、代码、实验与研究产物](/agent-data-benchmarks/s02_benchmark_map.html#science)：[AgentBench](https://arxiv.org/abs/2308.03688)；[SciCode](index.html#ref-42)；[LAB-Bench](index.html#ref-43)；[MLAgentBench](index.html#ref-44)；[MLE-bench](index.html#ref-45)；[BixBench](index.html#ref-46)；[BixBench 3](index.html#ref-47)；[AIRS-Bench](index.html#ref-48)；[TB Science](index.html#ref-15)
- [训练后仍保留基础评测](/agent-data-benchmarks/s02_benchmark_map.html#science)：[MMLU](https://arxiv.org/abs/2009.03300)；[GSM8K](https://arxiv.org/abs/2110.14168)；[GPQA](https://arxiv.org/abs/2311.12022)；[MMLU](index.html#ref-49)；[GSM8K](index.html#ref-50)；[IFEval](index.html#ref-51)；[GPQA](index.html#ref-52)
- [Pass@1、pass@k、pass^k和成本测量不同东西](/agent-data-benchmarks/s02_benchmark_map.html#metrics)：[HumanEval](https://arxiv.org/abs/2107.03374)
- [把正确性、有效性与运行成本拆开](/agent-data-benchmarks/s02_benchmark_map.html#metrics)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [待执行：为任务合成选择一组互补留出](/agent-data-benchmarks/s02_benchmark_map.html#selection)：[SWE-bench](https://arxiv.org/abs/2310.06770)；[SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)

### LLM 研究地图：数据、Agent RL、架构与推理

源文件：`content/series/llm-research-map-2026/index.html`

- [把前沿快讯接成可验证的研究链路](/llm-research-map-2026/#overview)：[Transformer](https://arxiv.org/abs/1706.03762)
- [按证据层次深入](/llm-research-map-2026/)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [后续最值得独立展开的选题](/llm-research-map-2026/#priorities)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [技术报告与引用如何保留](/llm-research-map-2026/#archive)：[DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression](https://arxiv.org/abs/2609.19969v1)

### 01 · Agent 数据与 benchmark：合成、Harbor 与审计

源文件：`content/series/llm-research-map-2026/s01_agent_data_bench.html`

- [先分清：轨迹、任务、环境和 benchmark](/llm-research-map-2026/s01_agent_data_bench.html#distinctions)：[[1]](index.html#ref-1)
- [四条数据合成路线，分别补什么](/llm-research-map-2026/s01_agent_data_bench.html#synthesis)：[SWE-smith [23]](index.html#ref-23)；[V4.1 §5.1.1 [1]](index.html#ref-1)；[NexForge [8]](index.html#ref-8)；[EvoSyn §4–5 [9]](index.html#ref-9)；[ProgramGym [10]](index.html#ref-10)
- [Harbor：把输出合同做成可执行验收](/llm-research-map-2026/s01_agent_data_bench.html#harbor)：[[35]](index.html#ref-35)；[[36]](index.html#ref-36)
- [一个科学数据整理任务怎样定义合同](/llm-research-map-2026/s01_agent_data_bench.html#harbor)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [迁移一致性：统一格式之后仍要重放](/llm-research-map-2026/s01_agent_data_bench.html#parity)：[[26]](index.html#ref-26)；[[34]](index.html#ref-34)；[[37]](index.html#ref-37)；[[38]](index.html#ref-38)
- [榜单审计要检查什么](/llm-research-map-2026/s01_agent_data_bench.html#audit)：[[11]](index.html#ref-11)；[[12]](index.html#ref-12)
- [待执行：从任务验收到合成闭环消融](/llm-research-map-2026/s01_agent_data_bench.html#experiments)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 02 · Agentic RL：训练目标、信用分配与异步更新

源文件：`content/series/llm-research-map-2026/s02_agentic_rl.html`

- [从算法名录转向四个设计维度](/llm-research-map-2026/s02_agentic_rl.html#map)：[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[GSPO](https://arxiv.org/abs/2507.18071)；[GiGPO](https://arxiv.org/abs/2505.10978v3)；[DAPO](https://arxiv.org/abs/2503.14476)；[Dr. GRPO](https://arxiv.org/abs/2503.20783)；[CISPO / MiniMax-M1](https://arxiv.org/abs/2506.13585v1)；[[16]](index.html#ref-16)
- [GRPO、GSPO、CISPO：三种不同的更新对象](/llm-research-map-2026/s02_agentic_rl.html#objectives)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[GSPO](https://arxiv.org/abs/2507.18071)；[CISPO / MiniMax-M1](https://arxiv.org/abs/2506.13585v1)
- [GRPO：同题采样、组内比较](/llm-research-map-2026/s02_agentic_rl.html#objectives)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[Dr. GRPO](https://arxiv.org/abs/2503.20783)；[[21]](index.html#ref-21)；[[22]](index.html#ref-22)
- [GSPO：长度归一的序列比例](/llm-research-map-2026/s02_agentic_rl.html#objectives)：[GSPO](https://arxiv.org/abs/2507.18071)；[[20]](index.html#ref-20)
- [CISPO：限幅的是IS权重](/llm-research-map-2026/s02_agentic_rl.html#objectives)：[CISPO / MiniMax-M1](https://arxiv.org/abs/2506.13585v1)；[[31]](index.html#ref-31)
- [多步信用分配：哪些动作影响了最终结果](/llm-research-map-2026/s02_agentic_rl.html#reading-section-6)：[GiGPO](https://arxiv.org/abs/2505.10978v3)；[GiGPO [18]](index.html#ref-18)；[RLDS [13]](index.html#ref-13)；[KnowGPO [14]](index.html#ref-14)；[Single-Rollout SAPO [15]](index.html#ref-15)；[SAMPO [16]](index.html#ref-16)
- [异质数据：组内标准化为什么仍会不平衡](/llm-research-map-2026/s02_agentic_rl.html#heterogeneity)：[Dr. GRPO](https://arxiv.org/abs/2503.20783)；[[21]](index.html#ref-21)；[[22]](index.html#ref-22)
- [异步有两种偏差，推理与训练还有第三种不一致](/llm-research-map-2026/s02_agentic_rl.html#asynchrony)：[[17]](index.html#ref-17)；[[19]](index.html#ref-19)；[[1]](index.html#ref-1)；[[28]](index.html#ref-28)；[[32]](index.html#ref-32)
- [待执行：三个可以形成独立研究笔记的消融](/llm-research-map-2026/s02_agentic_rl.html#experiments)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 04 · DeepSeek V4.1 架构：注意力机制、低精度与缓存

源文件：`content/series/llm-research-map-2026/s03_base_architecture.html`

- [先固定版本：V4 → V4.1 → 1017](/llm-research-map-2026/s03_base_architecture.html#versions)：[DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/abs/2606.19348v1)；[[1]](index.html#ref-1)；[V4 [2]](index.html#ref-2)；[09-10发布 [39]](index.html#ref-39)；[V4.1 v1 [1]](index.html#ref-1)；[1017 [40]](index.html#ref-40)
- [CED：长prompt主计算放在哪里](/llm-research-map-2026/s03_base_architecture.html#ced)：[[1] §2.2](index.html#ref-1)
- [张量来源：global C / Z 与本层 Q / SWA](/llm-research-map-2026/s03_base_architecture.html#ced)：[[1] §2.2–2.3](index.html#ref-1)
- [CSA2：共享KV、重算索引和复用候选是三件事](/llm-research-map-2026/s03_base_architecture.html#csa2)：[[1] §2.3](index.html#ref-1)
- [40层的实际计划](/llm-research-map-2026/s03_base_architecture.html#csa2)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Hierarchical indexer：先选block，再在池内重排](/llm-research-map-2026/s03_base_architecture.html#csa2)：[[1] §2.3.2](index.html#ref-1)
- [890 bytes/token究竟包括什么](/llm-research-map-2026/s03_base_architecture.html#cache)：[[1]](index.html#ref-1)
- [FP4格式：主KV与indexer用不同scale](/llm-research-map-2026/s03_base_architecture.html#cache)：[OCP MX v1.0规范](https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf)；[NVIDIA NVFP4格式说明（2025-06-24）](https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/)
- [890 B/token的逐项推导](/llm-research-map-2026/s03_base_architecture.html#cache)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Bounded replay：用计算换存储](/llm-research-map-2026/s03_base_architecture.html#cache)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Engram和Agent memory分别更新什么](/llm-research-map-2026/s03_base_architecture.html#engram)：[RAG](https://arxiv.org/abs/2005.11401)；[[3]](index.html#ref-3)；[[1]](index.html#ref-1)
- [MoE、mHC与Engram的实现规格](/llm-research-map-2026/s03_base_architecture.html#engram)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [与其他架构路线怎样对照](/llm-research-map-2026/s03_base_architecture.html#alternatives)：[Transformer](https://arxiv.org/abs/1706.03762)；[Multi-Token Prediction](https://arxiv.org/abs/2404.19737)；[Kimi K3: Open Frontier Intelligence](https://arxiv.org/abs/2607.24653v1)；[[5]](index.html#ref-5)；[[33]](index.html#ref-33)
- [待执行：把架构优势放进真实工作负载](/llm-research-map-2026/s03_base_architecture.html#experiments)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 06 · 扩散模型辅助的投机解码：方法比较与推理成本

源文件：`content/series/llm-research-map-2026/s04_inference_diffusion.html`

- [推理优化要先选对成本目标](/llm-research-map-2026/s04_inference_diffusion.html#budget)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [DFlash → DSpark → AdaFlash：分别改变哪一层](/llm-research-map-2026/s04_inference_diffusion.html#methods)：[DFlash: Block Diffusion for Flash Speculative Decoding](https://arxiv.org/abs/2602.06036v1)；[DSpark: Confidence-Scheduled Speculative Decoding with Semi-Autoregressive Generation](https://arxiv.org/abs/2607.05147v1)；[AdaFlash: Adaptive Speculative Decoding via On-Policy Distilled Diffusion Drafters](https://arxiv.org/abs/2607.19223v1)；[DFlash [6]](index.html#ref-6)；[DSpark §3 / 附录A [4]](index.html#ref-4)；[AdaFlash [7]](index.html#ref-7)
- [“精确保留target分布”有条件](/llm-research-map-2026/s04_inference_diffusion.html#exactness)：[Speculative Sampling](https://arxiv.org/abs/2302.01318)；[Speculative Decoding](https://arxiv.org/abs/2211.17192)
- [为什么“看完候选，再决定验证多少”可能出错](/llm-research-map-2026/s04_inference_diffusion.html#exactness)：[Speculative Sampling](https://arxiv.org/abs/2302.01318)；[Speculative Decoding](https://arxiv.org/abs/2211.17192)；[[4]](index.html#ref-4)
- [OPD：优化接受机会，不等于给最终Agent加reward](/llm-research-map-2026/s04_inference_diffusion.html#opd)：[MOPD](https://arxiv.org/abs/2606.30406v1)；[IM-MOPD](https://arxiv.org/abs/2609.34745)；[[7]](index.html#ref-7)；[[25]](index.html#ref-25)
- [待执行：一张真正能比较解码方案的实验矩阵](/llm-research-map-2026/s04_inference_diffusion.html#experiments)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 07 · GUI、科学 Agent、Skills 与持续学习

源文件：`content/series/llm-research-map-2026/s05_agent_frontiers.html`

- [从工具调用走向可验证的场景能力](/llm-research-map-2026/s05_agent_frontiers.html#scope)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [GUI：从单次点击准确率到长程恢复](/llm-research-map-2026/s05_agent_frontiers.html#gui)：[[42]](index.html#ref-42)
- [科学Agent：能运行、能提交、能支持结论是三层能力](/llm-research-map-2026/s05_agent_frontiers.html#science)：[[27]](index.html#ref-27)；[[10]](index.html#ref-10)
- [Skills：把流程文件变成可测的干预](/llm-research-map-2026/s05_agent_frontiers.html#skills)：[SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/abs/2602.12670v1)；[[29]](index.html#ref-29)；[[41]](index.html#ref-41)
- [Memory、harness、LoRA：持续学习应分层验收](/llm-research-map-2026/s05_agent_frontiers.html#adaptation)：[LoRA](https://arxiv.org/abs/2106.09685)；[[28]](index.html#ref-28)
- [并行Agent与多教师：一个减少关键路径，一个整合能力](/llm-research-map-2026/s05_agent_frontiers.html#multiagent)：[LoRA](https://arxiv.org/abs/2106.09685)；[[30]](index.html#ref-30)；[[25]](index.html#ref-25)；[[33]](index.html#ref-33)；[[1]](index.html#ref-1)
- [待执行：三个与作者方向最贴近的专题](/llm-research-map-2026/s05_agent_frontiers.html#experiments)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 03 · 前沿模型架构比较：注意力、专家与混合设计

源文件：`content/series/llm-research-map-2026/s06_architecture_landscape.html`

- [从单个模型案例，扩展到不同团队的架构选择](/llm-research-map-2026/s06_architecture_landscape.html#overview)：[71项来源索引](index.html#sources)
- [模型家族速查：版本、主干和证据分别登记](/llm-research-map-2026/s06_architecture_landscape.html#families)：[Transformer](https://arxiv.org/abs/1706.03762)；[Multi-Token Prediction](https://arxiv.org/abs/2404.19737)；[[1]](index.html#ref-1)；[[44–46]](index.html#ref-44)；[[71]](index.html#ref-71)；[[5]](index.html#ref-5)；[[47]](index.html#ref-47)；[[33]](index.html#ref-33)；[[50]](index.html#ref-50)；[[52–53]](index.html#ref-52)；[[65]](index.html#ref-65)；[[54–55]](index.html#ref-54)；[[56]](index.html#ref-56)；[[57–58]](index.html#ref-57)；[[59]](index.html#ref-59)
- [先理解四条历史访问路径](/llm-research-map-2026/s06_architecture_landscape.html#state)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [GDN → KDA：从整体遗忘到按通道控制](/llm-research-map-2026/s06_architecture_landscape.html#state)：[[49]](index.html#ref-49)；[[48] §2–3](index.html#ref-48)；[[5] §2.1](index.html#ref-5)
- [实际层数量：不要用一个“3:1”替代全部型号](/llm-research-map-2026/s06_architecture_landscape.html#state)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Qwen：混合状态、稀疏global与主干外的容量](/llm-research-map-2026/s06_architecture_landscape.html#qwen)：[[71]](index.html#ref-71)；[[44–46]](index.html#ref-44)；[[45]](index.html#ref-45)；[[46]](index.html#ref-46)
- [Kimi：KDA、深度选择与Stable LatentMoE共同扩展](/llm-research-map-2026/s06_architecture_landscape.html#kimi)：[RMSNorm](https://arxiv.org/abs/1910.07467)；[[5]](index.html#ref-5)；[[47]](index.html#ref-47)
- [Nemotron：混合子模块、LatentMoE与训练稳定性](/llm-research-map-2026/s06_architecture_landscape.html#nemotron)：[[33] §2](index.html#ref-33)；[[50]](index.html#ref-50)；[[51]](index.html#ref-51)；[[33] §2.7](index.html#ref-33)
- [GLM：旧报告、新配置与独立服务测量分层阅读](/llm-research-map-2026/s06_architecture_landscape.html#glm)：[[52]](index.html#ref-52)；[[53]](index.html#ref-53)；[[66]](index.html#ref-66)
- [AMD服务测量：能支持哪类结论？](/llm-research-map-2026/s06_architecture_landscape.html#glm)：[vLLM official docs](https://docs.vllm.ai/en/latest/)；[[65]](index.html#ref-65)
- [MiniMax：按GQA group选block的MSA](/llm-research-map-2026/s06_architecture_landscape.html#minimax)：[[54] v2](index.html#ref-54)；[[55]](index.html#ref-55)
- [MiMo：局部 / 全局主干与扩散drafter共同设计](/llm-research-map-2026/s06_architecture_landscape.html#mimo)：[[56]](index.html#ref-56)
- [Step：局部Attention、MTP与矩阵更新的数值细节](/llm-research-map-2026/s06_architecture_landscape.html#step)：[[57]](index.html#ref-57)；[[58]](index.html#ref-58)
- [Gemma 4：端侧、多模态和KV复用也是架构前沿](/llm-research-map-2026/s06_architecture_landscape.html#gemma)：[[59]](index.html#ref-59)
- [闭源前沿：记录披露内容，保留未知项](/llm-research-map-2026/s06_architecture_landscape.html#closed)：[Transformer](https://arxiv.org/abs/1706.03762)；[[67]](index.html#ref-67)；[[68]](index.html#ref-68)；[[69–70]](index.html#ref-69)
- [阅读和实验怎样形成可复用的结论](/llm-research-map-2026/s06_architecture_landscape.html#reading)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 05 · 架构与训练机制：残差、专家、优化器与递归计算

源文件：`content/series/llm-research-map-2026/s07_architecture_training.html`

- [模型架构之外，还要理解信息传递和更新方式](/llm-research-map-2026/s07_architecture_training.html#overview)：[统一索引](index.html#sources)
- [从固定残差累加，到选择深度与混合残差流](/llm-research-map-2026/s07_architecture_training.html#residual)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Attention Residuals：Attention轴在深度上](/llm-research-map-2026/s07_architecture_training.html#residual)：[[60]](index.html#ref-60)；[[5] §2.2](index.html#ref-5)
- [mHC：约束多路残差的混合矩阵](/llm-research-map-2026/s07_architecture_training.html#residual)：[[61] §3](index.html#ref-61)；[[1] §2.4.1](index.html#ref-1)；[[53]](index.html#ref-53)
- [Qwen GR：读4路流的元素门控](/llm-research-map-2026/s07_architecture_training.html#residual)：[[45]](index.html#ref-45)
- [LatentMoE：减少专家工作维度，容纳更细的专家](/llm-research-map-2026/s07_architecture_training.html#latent-moe)：[RMSNorm](https://arxiv.org/abs/1910.07467)；[[51]](index.html#ref-51)；[[5]](index.html#ref-5)
- [最小通信口径](/llm-research-map-2026/s07_architecture_training.html#latent-moe)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Muon：近似正交化的是更新矩阵](/llm-research-map-2026/s07_architecture_training.html#muon)：[[62]](index.html#ref-62)
- [工业配方：不同模型怎样拆矩阵和分工](/llm-research-map-2026/s07_architecture_training.html#muon)：[[62]](index.html#ref-62)；[[63]](index.html#ref-63)；[[5]](index.html#ref-5)；[[45]](index.html#ref-45)；[[56]](index.html#ref-56)；[[57]](index.html#ref-57)
- [分布式训练：本地切片不一定等于全矩阵更新](/llm-research-map-2026/s07_architecture_training.html#muon)：[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[[62]](index.html#ref-62)
- [FP4、FP8、BF16：先问是哪一类数值对象](/llm-research-map-2026/s07_architecture_training.html#precision)：[[1]](index.html#ref-1)；[[33]](index.html#ref-33)；[[56]](index.html#ref-56)；[[57]](index.html#ref-57)
- [Recurrent depth：推理预算也可以放进潜在计算](/llm-research-map-2026/s07_architecture_training.html#depth)：[[64]](index.html#ref-64)
- [连接Agentic RL：架构改变的是哪些训练条件](/llm-research-map-2026/s07_architecture_training.html#agent)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [待执行：把架构、优化和系统做成独立对照](/llm-research-map-2026/s07_architecture_training.html#experiments)：[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)

### LLM 训练全链路：从预训练到 Agent RL

源文件：`content/series/llm-training-lifecycle/index.html`

- [先看链路：能力、行为与反馈如何接起来](/llm-training-lifecycle/#overview)：[[12]](/llm-training-lifecycle/#ref-12)；[[13]](/llm-training-lifecycle/#ref-13)；[[27]](/llm-training-lifecycle/#ref-27)；[[10]](/llm-training-lifecycle/#ref-10)
- [四个训练阶段，五章阅读](/llm-training-lifecycle/)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [沿途究竟交付什么](/llm-training-lifecycle/#artifacts)：[DPO](https://arxiv.org/abs/2305.18290)
- [本次调研可以支持的结论](/llm-training-lifecycle/#findings)：[HellaSwag](https://arxiv.org/abs/1905.07830)；[[1]](/llm-training-lifecycle/#ref-1)；[[2]](/llm-training-lifecycle/#ref-2)；[[3]](/llm-training-lifecycle/#ref-3)；[[5]](/llm-training-lifecycle/#ref-5)；[[8]](/llm-training-lifecycle/#ref-8)；[[6]](/llm-training-lifecycle/#ref-6)；[[10]](/llm-training-lifecycle/#ref-10)；[[11]](/llm-training-lifecycle/#ref-11)；[[13]](/llm-training-lifecycle/#ref-13)
- [对原 Midtraining 调研的修订](/llm-training-lifecycle/#corrections)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 01 · 预训练：数据、训练目标与基础模型

源文件：`content/series/llm-training-lifecycle/s01_pretraining.html`

- [预训练要得到什么样的起点](/llm-training-lifecycle/s01_pretraining.html#purpose)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [数据治理先定义分布，再定义训练量](/llm-training-lifecycle/s01_pretraining.html#data)：[[16]](index.html#ref-16)；[[4]](index.html#ref-4)
- [Causal LM：每个 token 的条件预测](/llm-training-lifecycle/s01_pretraining.html#objective)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [FIM：把补全与编辑条件编码进因果序列](/llm-training-lifecycle/s01_pretraining.html#fim)：[[15]](index.html#ref-15)；[[8]](index.html#ref-8)
- [算力预算：参数、token 与实际吞吐](/llm-training-lifecycle/s01_pretraining.html#budget)：[Chinchilla](https://arxiv.org/abs/2203.15556)；[[14]](index.html#ref-14)；[[10]](index.html#ref-10)；[[26]](index.html#ref-26)；[[11]](index.html#ref-11)
- [长上下文与 late pretraining：课程和数据一起变](/llm-training-lifecycle/s01_pretraining.html#curriculum)：[[12]](index.html#ref-12)；[[3]](index.html#ref-3)；[[4]](index.html#ref-4)
- [训练系统保证可继续、可比较](/llm-training-lifecycle/s01_pretraining.html#systems)：[ZeRO](https://arxiv.org/abs/1910.02054)；[FSDP](https://arxiv.org/abs/2304.11277)；[Megatron parallelism](https://arxiv.org/abs/2104.04473)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)
- [什么时候进入 CPT 或后训练](/llm-training-lifecycle/s01_pretraining.html#handoff)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 02 · CPT 与 Agent Midtraining：配方、证据和数据

源文件：`content/series/llm-training-lifecycle/s02_midtraining.html`

- [阶段名称与训练目标要分开看](/llm-training-lifecycle/s02_midtraining.html#definitions)：[[1]](index.html#ref-1)；[[2]](index.html#ref-2)；[[9]](index.html#ref-9)
- [工业配方：Nemotron 的混合 CPT → 固定 SFT](/llm-training-lifecycle/s02_midtraining.html#recipe)：[[1]](index.html#ref-1)
- [受控证据：逐行核对实验条件](/llm-training-lifecycle/s02_midtraining.html#results)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [前沿路线：结构、交互与能力保留](/llm-training-lifecycle/s02_midtraining.html#landscape)：[HellaSwag](https://arxiv.org/abs/1905.07830)；[[2]](index.html#ref-2)；[[3]](index.html#ref-3)；[[4]](index.html#ref-4)；[[27]](index.html#ref-27)；[[5]](index.html#ref-5)；[[6]](index.html#ref-6)；[[7]](index.html#ref-7)；[[8]](index.html#ref-8)
- [数据与伪代码：一个 CSV 任务的四种视角](/llm-training-lifecycle/s02_midtraining.html#data)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [配比、回放和目标权重是三个独立选择](/llm-training-lifecycle/s02_midtraining.html#mixture)：[[6]](index.html#ref-6)
- [Harbor：把“值得继续训练吗”变成可检验问题](/llm-training-lifecycle/s02_midtraining.html#harbor)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [从工程轨迹迁到科学轨迹：保留数据角色](/llm-training-lifecycle/s02_midtraining.html#science-bridge)：[[1] Nemotron](index.html#ref-1)；[[2] Qwen3-Coder-Next](index.html#ref-2)；[[3] GLM-5](index.html#ref-3)；[[4] Olmo 3](index.html#ref-4)；[[27] 官方流程](index.html#ref-27)；[[5] MidTool](index.html#ref-5)；[[6] PRISM](index.html#ref-6)；[[7] SPT](index.html#ref-7)；[[8] Function-Aware FIM](index.html#ref-8)；[[9] 分布桥接](index.html#ref-9)

### 03 · 后训练方法概览：SFT、RFT、偏好优化与蒸馏

源文件：`content/series/llm-training-lifecycle/s03_sft_rft.html`

- [后训练方法按反馈来源区分](/llm-training-lifecycle/s03_sft_rft.html#taxonomy)：[DPO](https://arxiv.org/abs/2305.18290)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)；[[24]](index.html#ref-24)；[[25]](index.html#ref-25)
- [SFT：把能力变成稳定行为](/llm-training-lifecycle/s03_sft_rft.html#sft)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Mask=0 不会切断条件信息](/llm-training-lifecycle/s03_sft_rft.html#sft)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [成功轨迹也可能含错误动作](/llm-training-lifecycle/s03_sft_rft.html#sft)：[[3]](index.html#ref-3)
- [数据质量、覆盖与训练预算](/llm-training-lifecycle/s03_sft_rft.html#quality)：[LoRA](https://arxiv.org/abs/2106.09685)；[[2]](index.html#ref-2)
- [拒绝采样 RFT：先搜索，再把可靠路径变成示范](/llm-training-lifecycle/s03_sft_rft.html#rejection)：[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)；[[24]](index.html#ref-24)；[[13]](index.html#ref-13)
- [偏好阶段的输入与产物](/llm-training-lifecycle/s03_sft_rft.html#preference)：[DPO](https://arxiv.org/abs/2305.18290)
- [强化 RFT：转到结果反馈循环](/llm-training-lifecycle/s03_sft_rft.html#reinforcement)：[PPO](https://arxiv.org/abs/1707.06347)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[Human preference learning](https://arxiv.org/abs/1706.03741)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[[25]](index.html#ref-25)；[[19]](index.html#ref-19)；[[20]](index.html#ref-20)
- [教师信号的阶段交接](/llm-training-lifecycle/s03_sft_rft.html#distillation)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [把公开后训练方案放回全链路](/llm-training-lifecycle/s03_sft_rft.html#industry)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[[12]](index.html#ref-12)；[[13]](index.html#ref-13)；[[4]](index.html#ref-4)；[[27]](index.html#ref-27)；[[10]](index.html#ref-10)；[[11]](index.html#ref-11)
- [给 RL 的交接：可执行策略和可用反馈](/llm-training-lifecycle/s03_sft_rft.html#handoff)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 04 · RL、Agent 训练系统与 Harbor 评测

源文件：`content/series/llm-training-lifecycle/s04_rl_evaluation.html`

- [RL 的核心是采样、执行、评分、更新](/llm-training-lifecycle/s04_rl_evaluation.html#loop)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [CSV 示例：验证文件，不只验证回复](/llm-training-lifecycle/s04_rl_evaluation.html#reward)：[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[Human preference learning](https://arxiv.org/abs/1706.03741)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)
- [策略更新的交接条件](/llm-training-lifecycle/s04_rl_evaluation.html#citation-sources-3)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[Dr. GRPO](https://arxiv.org/abs/2503.20783)
- [Agent 训练系统：把长轨迹变成正确的更新批次](/llm-training-lifecycle/s04_rl_evaluation.html#systems)：[[3]](index.html#ref-3)
- [Harbor A–E：分别检验初始化与预算价值](/llm-training-lifecycle/s04_rl_evaluation.html#harbor)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [第一层：冻结下游条件](/llm-training-lifecycle/s04_rl_evaluation.html#harbor)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [第二层：控制总预算](/llm-training-lifecycle/s04_rl_evaluation.html#harbor)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [第三层：拆出 mask 与后续 RL 因素](/llm-training-lifecycle/s04_rl_evaluation.html#harbor)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [切分、协议与统计：让结论经得起复查](/llm-training-lifecycle/s04_rl_evaluation.html#protocol)：[HumanEval](https://arxiv.org/abs/2107.03374)
- [结果不理想，先定位哪一层失效](/llm-training-lifecycle/s04_rl_evaluation.html#diagnosis)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [最后交付的是模型与完整执行协议](/llm-training-lifecycle/s04_rl_evaluation.html#release)：无就近出处链接；需结合父节/目录/自拟示例判断。

### LLM Frontier · 滚动追踪

源文件：`content/posts/llm-frontier-2026/index.html`

- [动态速览如何成为可积累的知识](/llm-frontier-2026.html#frontier-evidence-bridge)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [阅读准备](/llm-frontier-2026.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [00  本期前沿速览](/llm-frontier-2026.html#overview)：[Transformer](https://arxiv.org/abs/1706.03762)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[MMLU](https://arxiv.org/abs/2009.03300)；[GPQA](https://arxiv.org/abs/2311.12022)；[SWE-bench](https://arxiv.org/abs/2310.06770)；[GSPO](https://arxiv.org/abs/2507.18071)；[Dr. GRPO](https://arxiv.org/abs/2503.20783)；[Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171)；[2502.05171](https://arxiv.org/abs/2502.05171)
- [01  开源模型最新迭代](/llm-frontier-2026.html#models)：[GQA](https://arxiv.org/abs/2305.13245)；[MQA](https://arxiv.org/abs/1911.02150)；[ViT](https://arxiv.org/abs/2010.11929)；[Qwen3-VL](https://arxiv.org/abs/2511.21631)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[OSWorld](https://arxiv.org/abs/2404.07972)；[Kimi K2.5: Visual Agentic Intelligence](https://arxiv.org/abs/2602.02276)；[DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models](https://arxiv.org/abs/2512.02556)；[HF moonshotai/Kimi-K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)；[Kimi 官方入口](https://www.kimi.ai)；[HF MiniMaxAI/MiniMax-M3.1-Flash](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)；[HF Mistral-Large-4-1T-A52B](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)；[technical report PDF](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf)；[Mistral 官方博客](https://mistral.ai/news/mistral-large-4-oss/)；[DeepSeek 官方 2026-10-17 发布说明](https://api-docs.deepseek.com/news/news261017/)；[HF deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)；[2602.15763](https://arxiv.org/abs/2602.15763)；[HF zai-org/GLM-5.3](https://huggingface.co/zai-org/GLM-5.3)；[GLM-5 技术报告 arXiv:2602.15763](https://arxiv.org/abs/2602.15763)；[HF zai-org/GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash)；[GLM-5 技术报告](https://arxiv.org/abs/2602.15763)；[2606.13392](https://arxiv.org/abs/2606.13392)；[HF MiniMaxAI/MiniMax-M3](https://huggingface.co/MiniMaxAI/MiniMax-M3)；[MiniMax Sparse Attention arXiv:2606.13392](https://arxiv.org/abs/2606.13392)；[MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3)；[HF mistralai/Mistral-Large-3-675B-Instruct-2512](https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512)；[Mistral 官方 news](https://mistral.ai/news)；[HF moonshotai/Kimi-K3](https://huggingface.co/moonshotai/Kimi-K3)；[Kimi 官方博客](https://www.kimi.com/blog/kimi-k3)；[GitHub MoonshotAI/Kimi-K3](https://github.com/MoonshotAI/Kimi-K3)；[DeepSeek-V4.1 技术报告 PDF（51 页）](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)；[HF 模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)；[DeepSeek 官方发布](https://api-docs.deepseek.com/news/news260910/)；[2602.02276](https://arxiv.org/abs/2602.02276)；[2512.02556](https://arxiv.org/abs/2512.02556)
- [02  闭源前沿模型全景](/llm-frontier-2026.html#frontier)：[GPQA](https://arxiv.org/abs/2311.12022)；[OpenAI API Changelog（2026-09-22、09-29、10-08）](https://developers.openai.com/api/docs/changelog)；[Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5)；[Claude Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5)；[Claude Haiku 5.5](https://www.anthropic.com/claude-haiku-5-5)
- [03  新架构：Loop Transformer 与循环深度](/llm-frontier-2026.html#arch)：[Transformer](https://arxiv.org/abs/1706.03762)；[HF GLM-5.3-Flash 模型卡](https://huggingface.co/zai-org/GLM-5.3-Flash)；[GLM-5 技术报告](https://arxiv.org/abs/2602.15763)；[Qwen3-Next 官方博客](https://qwen.ai/blog?id=qwen3-next)；[GitHub QwenLM/Qwen3.8-Flash-Next](https://github.com/QwenLM/Qwen3.8-Flash-Next)；[HF Blog: 注意力架构之争](https://huggingface.co/blog)
- [3.1 循环深度潜空间推理（Recurrent Depth） FACT](/llm-frontier-2026.html#arch)：[Latent thoughts theory](https://arxiv.org/abs/2502.17416)；[Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171)；[2502.05171](https://arxiv.org/abs/2502.05171)
- [⚠️ 3.2 「GPT-6(Astra) 使用 Looped Transformer」= 传闻  RUMOR](/llm-frontier-2026.html#arch)：[Transformer](https://arxiv.org/abs/1706.03762)
- [3.3 其它架构信号  FACT](/llm-frontier-2026.html#arch)：[Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention](https://arxiv.org/abs/2502.11089)；[Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality](https://arxiv.org/abs/2405.21060)；[Nemotron 3 Nano: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning](https://arxiv.org/abs/2512.20848)；[Titans: Learning to Memorize at Test Time](https://arxiv.org/abs/2501.00663)；[Memory Layers at Scale](https://arxiv.org/abs/2412.09764)；[2502.11089](https://arxiv.org/abs/2502.11089)；[2405.21060](https://arxiv.org/abs/2405.21060)；[2512.20848](https://arxiv.org/abs/2512.20848)；[2501.00663](https://arxiv.org/abs/2501.00663)；[2412.09764](https://arxiv.org/abs/2412.09764)
- [04  优化器：Muon 与后 Adam 时代](/llm-frontier-2026.html#optimizer)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [4.1 核心思想  FACT](/llm-frontier-2026.html#optimizer)：[Old Optimizer, New Norm: An Anthology](https://arxiv.org/abs/2409.20325)；[2409.20325](https://arxiv.org/abs/2409.20325)
- [4.2 规模化与工业落地  FACT](/llm-frontier-2026.html#optimizer)：[Muon is Scalable for LLM Training](https://arxiv.org/abs/2502.16982)；[Kimi K2: Open Agentic Intelligence](https://arxiv.org/abs/2507.20534)；[2502.16982](https://arxiv.org/abs/2502.16982)；[2507.20534](https://arxiv.org/abs/2507.20534)
- [4.3 优化器对照](/llm-frontier-2026.html#optimizer)：[SOAP: Improving and Stabilizing Shampoo using Adam](https://arxiv.org/abs/2409.11321)；[The Road Less Scheduled](https://arxiv.org/abs/2405.15682)；[2409.11321](https://arxiv.org/abs/2409.11321)；[2405.15682](https://arxiv.org/abs/2405.15682)
- [05  Agent 最新进展](/llm-frontier-2026.html#agent)：[ReAct](https://arxiv.org/abs/2210.03629)；[RAG](https://arxiv.org/abs/2005.11401)；[OSWorld](https://arxiv.org/abs/2404.07972)；[τ-bench](https://arxiv.org/abs/2406.12045)；[UI-TARS: Pioneering Automated GUI Interaction with Native Agents](https://arxiv.org/abs/2501.12326)；[The Landscape of Agentic Reinforcement Learning for LLMs: A Survey](https://arxiv.org/abs/2509.02547)；[SWE-RL: Advancing LLM Reasoning via Reinforcement Learning on Open Software Evolution](https://arxiv.org/abs/2502.18449)；[Darwin Gödel Machine](https://arxiv.org/abs/2505.22954)；[SEAL / Self-Adapting LLMs](https://arxiv.org/abs/2506.10943)；[MetaSkill-Evolve](https://arxiv.org/abs/2607.05297)；[AI research agent RSI](https://arxiv.org/abs/2609.26457)；[2501.12326](https://arxiv.org/abs/2501.12326)；[2509.02547](https://arxiv.org/abs/2509.02547)；[2502.18449](https://arxiv.org/abs/2502.18449)
- [06  RL 算法前沿（GRPO 家族 / RLVR）](/llm-frontier-2026.html#rl)：[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[Reward shaping](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[GSPO](https://arxiv.org/abs/2507.18071)；[DAPO](https://arxiv.org/abs/2503.14476)；[Dr. GRPO](https://arxiv.org/abs/2503.20783)；[The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models](https://arxiv.org/abs/2505.22617)；[2507.18071](https://arxiv.org/abs/2507.18071)；[2505.22617](https://arxiv.org/abs/2505.22617)；[2503.20783](https://arxiv.org/abs/2503.20783)
- [07  OPD（On-Policy Distillation）提要](/llm-frontier-2026.html#opd)：[InternVL3.5](https://arxiv.org/abs/2508.18265)；[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[MOPD](https://arxiv.org/abs/2606.30406v1)；[IM-MOPD](https://arxiv.org/abs/2609.34745)；[MOPD](https://arxiv.org/abs/2606.30406)；[MOPD arXiv:2606.30406 §3.2](https://arxiv.org/abs/2606.30406)；[MOPD: Multi-Teacher On-Policy Distillation for Capability Integration in LLM Post-Training](https://arxiv.org/abs/2606.30406)；[arXiv:2606.30406](https://arxiv.org/abs/2606.30406)；[HF Papers 索引](https://huggingface.co/papers/2606.30406)；[2606.30406](https://arxiv.org/abs/2606.30406)
- [08  训练策略](/llm-frontier-2026.html#training)：[RoPE](https://arxiv.org/abs/2104.09864)；[Multi-Token Prediction](https://arxiv.org/abs/2404.19737)；[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[Qwen3 Technical Report](https://arxiv.org/abs/2505.09388)；[DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437)；[2505.09388](https://arxiv.org/abs/2505.09388)；[2412.19437](https://arxiv.org/abs/2412.19437)
- [09  Benchmark（含 Terminal-Bench 专项）](/llm-frontier-2026.html#bench)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [9.1 Terminal-Bench 专项核查  FACT](/llm-frontier-2026.html#bench)：[Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces](https://arxiv.org/abs/2601.11868)；[2601.11868](https://arxiv.org/abs/2601.11868)
- [9.2 推理 / 通用 / Agent 基准对照](/llm-frontier-2026.html#bench)：[MMLU](https://arxiv.org/abs/2009.03300)；[GPQA](https://arxiv.org/abs/2311.12022)；[SWE-bench](https://arxiv.org/abs/2310.06770)；[τ-bench](https://arxiv.org/abs/2406.12045)；[SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)
- [10  Protein LLM（领域 LLM + Agent 切片）](/llm-frontier-2026.html#protein)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [10.1 蛋白 / 基因组语言模型  FACT](/llm-frontier-2026.html#protein)：[On the Reliability of AI Methods in Drug Discovery: Evaluation of Boltz-2 for Structure and Binding Affinity Prediction](https://arxiv.org/abs/2603.05532)；[2603.05532](https://arxiv.org/abs/2603.05532)
- [10.2 蛋白 Agent + 工具 + RL](/llm-frontier-2026.html#protein)：[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[CAPO v5](https://arxiv.org/abs/2604.18401v5)；[Interleaved Tool-Call Reasoning for Protein Function Understanding](https://arxiv.org/abs/2601.03604)；[Reflection Pretraining Enables Token-Level Self-Correction in Biological Sequence Models](https://arxiv.org/abs/2512.20954)；[From Supervision to Exploration: What Does Protein Language Model Learn During Reinforcement Learning?](https://arxiv.org/abs/2510.01571)；[2601.03604](https://arxiv.org/abs/2601.03604)；[2512.20954](https://arxiv.org/abs/2512.20954)；[2510.01571](https://arxiv.org/abs/2510.01571)
- [11  事实 vs 传闻（分栏存档）](/llm-frontier-2026.html#rumor)：[SWE-bench](https://arxiv.org/abs/2310.06770)；[OSWorld](https://arxiv.org/abs/2404.07972)；[SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)
- [12  更新日志](/llm-frontier-2026.html#changelog)：[2606.30406](https://arxiv.org/abs/2606.30406)

### Agentic RL 全景指南

源文件：`content/posts/agentic-rl-guide/index.html`

- [把算法选择放回任务、采样与系统](/agentic-rl-guide.html#multi-task-bridge)：[DeepSeekMath / GRPO](https://arxiv.org/abs/2402.03300)；[Dr.GRPO](https://arxiv.org/abs/2503.20783)；[DAPO](https://arxiv.org/abs/2503.14476)
- [阅读准备](/agentic-rl-guide.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [目录导航](/agentic-rl-guide.html#sidebar)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [引言：为什么 Agentic RL 成为最热的方向](/agentic-rl-guide.html#intro)：[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[HumanEval](https://arxiv.org/abs/2107.03374)；[Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?](https://arxiv.org/abs/2504.13837)；[2504.13837](https://arxiv.org/abs/2504.13837)
- [数学先修与现代训练目标](/agentic-rl-guide.html#math-overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [II  经典算法族谱](/agentic-rl-guide.html#part2)：[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)
- [2.4 族谱总图](/agentic-rl-guide.html#family-tree)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [2.5 三大家族核心对比](/agentic-rl-guide.html#citation-sources-8)：[DPO](https://arxiv.org/abs/2305.18290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[Human preference learning](https://arxiv.org/abs/1706.03741)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[GSPO](https://arxiv.org/abs/2507.18071)；[GiGPO](https://arxiv.org/abs/2505.10978v3)；[RAGEN / StarPO](https://arxiv.org/abs/2504.20073)
- [III  Agentic RL 核心问题](/agentic-rl-guide.html#part3)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [3.1 RLVR Ceiling：纯推理 RL 的天花板](/agentic-rl-guide.html#rlvr-ceiling)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[HumanEval](https://arxiv.org/abs/2107.03374)；[Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?](https://arxiv.org/abs/2504.13837)；[2504.13837](https://arxiv.org/abs/2504.13837)
- [3.2 信用分配问题（Credit Assignment）](/agentic-rl-guide.html#credit)：[PPO](https://arxiv.org/abs/1707.06347)；[GAE](https://arxiv.org/abs/1506.02438)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[StepPO v1](https://arxiv.org/abs/2604.18401v1)；[GiGPO](https://arxiv.org/abs/2505.10978v3)；[Turn-PPO: Turn-Level Advantage Estimation with PPO for Improved Multi-Turn RL in Agentic LLMs](https://arxiv.org/abs/2512.17008)；[Group-in-Group Policy Optimization for LLM Agent Training](https://arxiv.org/abs/2505.10978)；[2512.17008](https://arxiv.org/abs/2512.17008)；[2604.18401](https://arxiv.org/abs/2604.18401)；[2505.10978](https://arxiv.org/abs/2505.10978)
- [3.3 多轮 RL（Multi-turn Reinforcement Learning）](/agentic-rl-guide.html#multi-turn)：[PPO](https://arxiv.org/abs/1707.06347)；[GAE](https://arxiv.org/abs/1506.02438)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[StepPO v1](https://arxiv.org/abs/2604.18401v1)；[RAGEN / StarPO](https://arxiv.org/abs/2504.20073)
- [3.4 工具调用 RL（Tool-Use RL）](/agentic-rl-guide.html#tool-rl)：[MathVista](https://arxiv.org/abs/2310.02255)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[Process supervision](https://arxiv.org/abs/2305.20050)
- [3.5 Off-Policy 优化](/agentic-rl-guide.html#offpolicy)：[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[TRL](https://huggingface.co/docs/trl/index)；[Trust Region On-Policy Distillation](https://arxiv.org/abs/2606.01249)；[2606.01249](https://arxiv.org/abs/2606.01249)
- [IV  前沿算法创新](/agentic-rl-guide.html#part4)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)
- [4.1 GSPO — Group Sequence Policy Optimization](/agentic-rl-guide.html#gspo)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[GSPO](https://arxiv.org/abs/2507.18071)；[2507.18071](https://arxiv.org/abs/2507.18071)
- [4.2 StepPO — Step-Aligned Policy Optimization](/agentic-rl-guide.html#steppo)：[GAE](https://arxiv.org/abs/1506.02438)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[StepPO v1](https://arxiv.org/abs/2604.18401v1)；[2604.18401](https://arxiv.org/abs/2604.18401)
- [4.3 ARPO — Adaptive Rollout Policy Optimization](/agentic-rl-guide.html#arpo)：[ARPO](https://arxiv.org/abs/2507.19849v1)；[Agentic Reinforced Policy Optimization](https://arxiv.org/abs/2507.19849)；[2507.19849](https://arxiv.org/abs/2507.19849)
- [4.4 GiGPO — Group-in-Group Policy Optimization](/agentic-rl-guide.html#gigpo)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[SWE-bench](https://arxiv.org/abs/2310.06770)；[GiGPO](https://arxiv.org/abs/2505.10978v3)；[Group-in-Group Policy Optimization for LLM Agent Training](https://arxiv.org/abs/2505.10978)；[2505.10978](https://arxiv.org/abs/2505.10978)
- [4.5 正交叠加：多维度改进的自由组合](/agentic-rl-guide.html#ortho)：[GAE](https://arxiv.org/abs/1506.02438)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[GSPO](https://arxiv.org/abs/2507.18071)；[StepPO v1](https://arxiv.org/abs/2604.18401v1)；[ARPO](https://arxiv.org/abs/2507.19849v1)；[GiGPO](https://arxiv.org/abs/2505.10978v3)；[DAPO](https://arxiv.org/abs/2503.14476)；[RAGEN / StarPO](https://arxiv.org/abs/2504.20073)
- [4.6 2026 前沿新算法](/agentic-rl-guide.html#algo-2026)：[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[Process supervision](https://arxiv.org/abs/2305.20050)；[REINFORCE](https://doi.org/10.1007/BF00992696)；[CISPO / MiniMax-M1](https://arxiv.org/abs/2506.13585v1)；[Tree Search for LLM Agent Reinforcement Learning](https://arxiv.org/abs/2509.21240)；[T$^2$PO: Uncertainty-Guided Exploration Control for Stable Multi-Turn Agentic Reinforcement Learning](https://arxiv.org/abs/2605.02178)；[Where Hindsight Credit Can Reside: A Signed-Capacity View of Token Updates in RLVR](https://arxiv.org/abs/2604.11056)；[ResT: Reshaping Token-Level Policy Gradients for Tool-Use Large Language Models](https://arxiv.org/abs/2509.21826)；[RAGEN-2: Reasoning Collapse in Agentic RL](https://arxiv.org/abs/2604.06268)；[2509.21240](https://arxiv.org/abs/2509.21240)；[2605.02178](https://arxiv.org/abs/2605.02178)；[2604.11056](https://arxiv.org/abs/2604.11056)；[2509.21826](https://arxiv.org/abs/2509.21826)；[2604.06268](https://arxiv.org/abs/2604.06268)
- [V  OPD — On-Policy Distillation（在策略蒸馏）](/agentic-rl-guide.html#part5)：[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)
- [5.3 Sparse-to-Dense 完整 Pipeline](/agentic-rl-guide.html#opd-pipeline)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[Beyond GRPO and On-Policy Distillation: An Empirical Sparse-to-Dense Reward Principle for Language-Model Post-Training](https://arxiv.org/abs/2605.12483)；[2605.12483](https://arxiv.org/abs/2605.12483)
- [5.4 OPD 前沿变体](/agentic-rl-guide.html#opd-variants)：[InternVL3.5](https://arxiv.org/abs/2508.18265)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[Trust Region On-Policy Distillation](https://arxiv.org/abs/2606.01249)；[Learning beyond Teacher: Generalized On-Policy Distillation with Reward Extrapolation](https://arxiv.org/abs/2602.12125)；[Scaling Reasoning Efficiently via Relaxed On-Policy Distillation](https://arxiv.org/abs/2603.11137)；[Beyond GRPO and On-Policy Distillation: An Empirical Sparse-to-Dense Reward Principle for Language-Model Post-Training](https://arxiv.org/abs/2605.12483)；[MOPD: Multi-Teacher On-Policy Distillation for Capability Integration in LLM Post-Training](https://arxiv.org/abs/2606.30406)；[2606.01249](https://arxiv.org/abs/2606.01249)；[2602.12125](https://arxiv.org/abs/2602.12125)；[2603.11137](https://arxiv.org/abs/2603.11137)；[2605.12483](https://arxiv.org/abs/2605.12483)；[2606.30406](https://arxiv.org/abs/2606.30406)
- [5.5 Agentic OPD 变体（多轮 Agent 蒸馏）](/agentic-rl-guide.html#opd-agentic)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[SOD: Step-wise On-policy Distillation for Small Language Model Agents](https://arxiv.org/abs/2605.07725)；[TurnOPD: Making On-Policy Distillation Turn-Aware for Efficient Long-Horizon Agent Training](https://arxiv.org/abs/2607.05804)；[ATOD: Annealed Turn-Aware On-Policy Distillation for Multi-Turn Agentic Tasks](https://arxiv.org/abs/2606.27814)；[MAD-OPD: Breaking the Ceiling in On-Policy Distillation via Multi-Agent Debate](https://arxiv.org/abs/2605.01347)；[Self-Distilled Reasoner: On-Policy Self-Distillation for Large Language Models](https://arxiv.org/abs/2601.18734)；[On-Policy Context Distillation for Language Models](https://arxiv.org/abs/2602.12275)；[Rethinking On-Policy Self-Distillation for Thinking Models](https://arxiv.org/abs/2607.05184)；[2605.07725](https://arxiv.org/abs/2605.07725)；[2607.05804](https://arxiv.org/abs/2607.05804)；[2606.27814](https://arxiv.org/abs/2606.27814)；[2605.01347](https://arxiv.org/abs/2605.01347)；[2601.18734](https://arxiv.org/abs/2601.18734)；[2602.12275](https://arxiv.org/abs/2602.12275)；[2607.05184](https://arxiv.org/abs/2607.05184)
- [VI  开源大模型 RL 实践](/agentic-rl-guide.html#part6)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [6.1 DeepSeek-R1](/agentic-rl-guide.html#deepseek-r1)：[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[DAPO](https://arxiv.org/abs/2503.14476)；[DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/abs/2606.19348)；[2501.12948](https://arxiv.org/abs/2501.12948)；[2606.19348](https://arxiv.org/abs/2606.19348)
- [6.2 Kimi k1.5 / K2](/agentic-rl-guide.html#kimi)：[SWE-bench](https://arxiv.org/abs/2310.06770)；[SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)；[Kimi k1.5: Scaling Reinforcement Learning with LLMs](https://arxiv.org/abs/2501.12599)；[Kimi K2.5: Visual Agentic Intelligence](https://arxiv.org/abs/2602.02276)；[2501.12599](https://arxiv.org/abs/2501.12599)；[2602.02276](https://arxiv.org/abs/2602.02276)
- [6.3 Qwen3](/agentic-rl-guide.html#qwen3)：[SWE-bench](https://arxiv.org/abs/2310.06770)；[SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)；[GSPO](https://arxiv.org/abs/2507.18071)；[Qwen3-Coder-Next Technical Report](https://arxiv.org/abs/2603.00729)；[2603.00729](https://arxiv.org/abs/2603.00729)
- [6.4 GLM-4.5 / GLM-5 / GLM-5.2](/agentic-rl-guide.html#glm)：[Transformer](https://arxiv.org/abs/1706.03762)；[Multi-Token Prediction](https://arxiv.org/abs/2404.19737)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[SWE-bench](https://arxiv.org/abs/2310.06770)；[WebArena](https://arxiv.org/abs/2307.13854)；[OSWorld](https://arxiv.org/abs/2404.07972)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)；[GiGPO](https://arxiv.org/abs/2505.10978v3)；[Dr. GRPO](https://arxiv.org/abs/2503.20783)；[GLM-5: from Vibe Coding to Agentic Engineering](https://arxiv.org/abs/2602.15763)；[Single-Rollout Asynchronous Optimization for Agentic Reinforcement Learning](https://arxiv.org/abs/2607.07508)；[Is One Layer Enough? Training A Single Transformer Layer Can Match Full-Parameter RL Training](https://arxiv.org/abs/2607.01232)；[AutoGLM: Autonomous Foundation Agents for GUIs](https://arxiv.org/abs/2411.00820)；[WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning](https://arxiv.org/abs/2411.02337)；[ComputerRL: Scaling End-to-End Online Reinforcement Learning for Computer Use Agents](https://arxiv.org/abs/2508.14040)；[GLM-5V-Turbo: Toward a Native Foundation Model for Multimodal Agents](https://arxiv.org/abs/2604.26752)；[2602.15763](https://arxiv.org/abs/2602.15763)；[2607.07508](https://arxiv.org/abs/2607.07508)；[2607.01232](https://arxiv.org/abs/2607.01232)；[2411.00820](https://arxiv.org/abs/2411.00820)；[2411.02337](https://arxiv.org/abs/2411.02337)；[2508.14040](https://arxiv.org/abs/2508.14040)；[2604.26752](https://arxiv.org/abs/2604.26752)
- [VII  Agentic 系统与基础设施](/agentic-rl-guide.html#part7)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [7.1 Coding Agent RL 全景](/agentic-rl-guide.html#coding-agents)：[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[SWE-bench](https://arxiv.org/abs/2310.06770)；[SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)；[CISPO / MiniMax-M1](https://arxiv.org/abs/2506.13585v1)；[The MiniMax-M2 Series: Mini Activations Unleashing Max Real-World Intelligence](https://arxiv.org/abs/2605.26494)；[2605.26494](https://arxiv.org/abs/2605.26494)
- [7.4 推荐开源 Repo（按 Star 排序）](/agentic-rl-guide.html#github-repos)：[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[verl](https://verl.readthedocs.io/en/latest/)；[Ray](https://docs.ray.io/en/latest/)；[OpenRLHF](https://github.com/OpenRLHF/OpenRLHF)；[TRL](https://huggingface.co/docs/trl/index)；[GiGPO](https://arxiv.org/abs/2505.10978v3)；[DAPO](https://arxiv.org/abs/2503.14476)；[Dr. GRPO](https://arxiv.org/abs/2503.20783)；[RAGEN / StarPO](https://arxiv.org/abs/2504.20073)
- [7.5 GUI / Web / Desktop Agent RL](/agentic-rl-guide.html#gui-agents)：[Actor-Critic / A3C](https://arxiv.org/abs/1602.01783)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[WebArena](https://arxiv.org/abs/2307.13854)；[OSWorld](https://arxiv.org/abs/2404.07972)；[AutoGLM: Autonomous Foundation Agents for GUIs](https://arxiv.org/abs/2411.00820)；[WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning](https://arxiv.org/abs/2411.02337)；[ComputerRL: Scaling End-to-End Online Reinforcement Learning for Computer Use Agents](https://arxiv.org/abs/2508.14040)；[WebAgent-R1: Training Web Agents via End-to-End Multi-Turn Reinforcement Learning](https://arxiv.org/abs/2505.16421)；[DynaWeb: Model-Based Reinforcement Learning of Web Agents](https://arxiv.org/abs/2601.22149)；[2411.00820](https://arxiv.org/abs/2411.00820)；[2411.02337](https://arxiv.org/abs/2411.02337)；[2508.14040](https://arxiv.org/abs/2508.14040)；[2505.16421](https://arxiv.org/abs/2505.16421)；[2601.22149](https://arxiv.org/abs/2601.22149)
- [VIII  面试高频 QA](/agentic-rl-guide.html#part8)：[FSDP](https://arxiv.org/abs/2304.11277)；[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[GAE](https://arxiv.org/abs/1506.02438)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[ReAct](https://arxiv.org/abs/2210.03629)；[Process supervision](https://arxiv.org/abs/2305.20050)；[HumanEval](https://arxiv.org/abs/2107.03374)；[SWE-bench](https://arxiv.org/abs/2310.06770)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[Ray](https://docs.ray.io/en/latest/)；[TRL](https://huggingface.co/docs/trl/index)；[StepPO v1](https://arxiv.org/abs/2604.18401v1)；[GiGPO](https://arxiv.org/abs/2505.10978v3)；[DAPO](https://arxiv.org/abs/2503.14476)；[CISPO / MiniMax-M1](https://arxiv.org/abs/2506.13585v1)；[RAGEN / StarPO](https://arxiv.org/abs/2504.20073)；[Agent Lightning](https://arxiv.org/abs/2508.03680)；[Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?](https://arxiv.org/abs/2504.13837)；[Turn-PPO: Turn-Level Advantage Estimation with PPO for Improved Multi-Turn RL in Agentic LLMs](https://arxiv.org/abs/2512.17008)；[2504.13837](https://arxiv.org/abs/2504.13837)；[2512.17008](https://arxiv.org/abs/2512.17008)；[2604.18401](https://arxiv.org/abs/2604.18401)
- [参考文献](/agentic-rl-guide.html#ref)：[2305.18290](https://arxiv.org/abs/2305.18290)；[2501.12948](https://arxiv.org/abs/2501.12948)；[2501.12599](https://arxiv.org/abs/2501.12599)；[2602.15763](https://arxiv.org/abs/2602.15763)；[2504.13837](https://arxiv.org/abs/2504.13837)；[2505.10978](https://arxiv.org/abs/2505.10978)；[2507.18071](https://arxiv.org/abs/2507.18071)；[2507.19849](https://arxiv.org/abs/2507.19849)；[2604.18401](https://arxiv.org/abs/2604.18401)；[2512.17008](https://arxiv.org/abs/2512.17008)；[2606.01249](https://arxiv.org/abs/2606.01249)；[2504.20073](https://arxiv.org/abs/2504.20073)；[2502.18449](https://arxiv.org/abs/2502.18449)；[2509.23045](https://arxiv.org/abs/2509.23045)；[2603.00729](https://arxiv.org/abs/2603.00729)；[2508.03680](https://arxiv.org/abs/2508.03680)；[2510.01132](https://arxiv.org/abs/2510.01132)；[2606.19348](https://arxiv.org/abs/2606.19348)；[2607.07508](https://arxiv.org/abs/2607.07508)；[2607.01232](https://arxiv.org/abs/2607.01232)；[2411.00820](https://arxiv.org/abs/2411.00820)；[2411.02337](https://arxiv.org/abs/2411.02337)；[2604.26752](https://arxiv.org/abs/2604.26752)；[2508.14040](https://arxiv.org/abs/2508.14040)；[2605.24220](https://arxiv.org/abs/2605.24220)；[2603.18815](https://arxiv.org/abs/2603.18815)；[2505.16421](https://arxiv.org/abs/2505.16421)；[2601.22149](https://arxiv.org/abs/2601.22149)；[2604.26326](https://arxiv.org/abs/2604.26326)；[2511.20718](https://arxiv.org/abs/2511.20718)；[2604.02869](https://arxiv.org/abs/2604.02869)；[2601.20614](https://arxiv.org/abs/2601.20614)；[2601.18734](https://arxiv.org/abs/2601.18734)；[2602.12275](https://arxiv.org/abs/2602.12275)；[2607.05184](https://arxiv.org/abs/2607.05184)；[2602.02276](https://arxiv.org/abs/2602.02276)；[2605.26494](https://arxiv.org/abs/2605.26494)；[2509.21240](https://arxiv.org/abs/2509.21240)；[2605.02178](https://arxiv.org/abs/2605.02178)；[2604.11056](https://arxiv.org/abs/2604.11056)；[2509.21826](https://arxiv.org/abs/2509.21826)；[2604.06268](https://arxiv.org/abs/2604.06268)；[2602.16165](https://arxiv.org/abs/2602.16165)；[2506.24119](https://arxiv.org/abs/2506.24119)；[2602.02488](https://arxiv.org/abs/2602.02488)；[2605.25507](https://arxiv.org/abs/2605.25507)；[2604.09459](https://arxiv.org/abs/2604.09459)；[2510.05592](https://arxiv.org/abs/2510.05592)；[2507.02259](https://arxiv.org/abs/2507.02259)；[2505.06120](https://arxiv.org/abs/2505.06120)；[2602.07729](https://arxiv.org/abs/2602.07729)；[2602.02710](https://arxiv.org/abs/2602.02710)；[2605.21125](https://arxiv.org/abs/2605.21125)；[2509.15207](https://arxiv.org/abs/2509.15207)；[2601.14209](https://arxiv.org/abs/2601.14209)；[2509.08755](https://arxiv.org/abs/2509.08755)；[2508.18669](https://arxiv.org/abs/2508.18669)；[2506.06632](https://arxiv.org/abs/2506.06632)；[2509.25300](https://arxiv.org/abs/2509.25300)；[2602.12125](https://arxiv.org/abs/2602.12125)；[2603.11137](https://arxiv.org/abs/2603.11137)；[2605.12483](https://arxiv.org/abs/2605.12483)；[2605.07725](https://arxiv.org/abs/2605.07725)；[2607.05804](https://arxiv.org/abs/2607.05804)；[2606.27814](https://arxiv.org/abs/2606.27814)；[2605.01347](https://arxiv.org/abs/2605.01347)；[2604.13016](https://arxiv.org/abs/2604.13016)；[2604.00626](https://arxiv.org/abs/2604.00626)；[2405.14734](https://arxiv.org/abs/2405.14734)；[2509.02547v5](https://arxiv.org/abs/2509.02547v5)；[GitHub](https://github.com/TsinghuaC3I/Awesome-RL-for-LRMs)；[GitHub](https://github.com/opendilab/awesome-RLVR)；[Substack](https://cameronrwolfe.substack.com/p/agentic-rl)；[GitHub](https://github.com/ventr1c/Awesome-RL-based-Agentic-Search-Papers)

### 扩散语言模型前沿调研

源文件：`content/series/dlm-survey/index.html`

- [系列阅读准备](/dlm-survey/)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [本轮基础复核与贯通路径](/dlm-survey/#foundations)：[Transformer](https://arxiv.org/abs/1706.03762)；[LLaDA](https://arxiv.org/abs/2502.09992)；[Scaling Laws](https://arxiv.org/abs/2001.08361)；[Latent thoughts theory](https://arxiv.org/abs/2502.17416)；[DDPM](https://arxiv.org/abs/2006.11239)；[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)；[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[VAE](https://arxiv.org/abs/1312.6114)

### Transformer Decoder：前向计算与张量维度

源文件：`content/posts/transformer-decoder-flow/index.html`

- [阅读准备](/transformer-decoder-flow.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [从张量图走向模型与部署](/transformer-decoder-flow.html#architecture-bridge)：[GQA](https://arxiv.org/abs/2305.13245)；[Attention原论文](https://arxiv.org/abs/1706.03762v7)；[GQA](https://arxiv.org/abs/2305.13245v3)
- [🎓  一、训练时（并行输入整段序列）](/transformer-decoder-flow.html#citation-sources-3)：[Transformer](https://arxiv.org/abs/1706.03762)
- [记号约定](/transformer-decoder-flow.html#citation-sources-4)：[Transformer](https://arxiv.org/abs/1706.03762)
- [输入与嵌入](/transformer-decoder-flow.html#citation-sources-5)：[Transformer](https://arxiv.org/abs/1706.03762)；[RoPE](https://arxiv.org/abs/2104.09864)
- [一个 Decoder Block（以第 $i$ 层为例）](/transformer-decoder-flow.html#citation-sources-6)：[Transformer](https://arxiv.org/abs/1706.03762)；[RMSNorm](https://arxiv.org/abs/1910.07467)；[RoPE](https://arxiv.org/abs/2104.09864)；[SwiGLU](https://arxiv.org/abs/2002.05202)；[LayerNorm](https://arxiv.org/abs/1607.06450)
- [重复 $N$ 个 Decoder Block](/transformer-decoder-flow.html#citation-sources-7)：[Transformer](https://arxiv.org/abs/1706.03762)
- [最终输出 logits](/transformer-decoder-flow.html#citation-sources-8)：[Transformer](https://arxiv.org/abs/1706.03762)
- [Loss](/transformer-decoder-flow.html#citation-sources-9)：[Transformer](https://arxiv.org/abs/1706.03762)
- [🚀  二、推理时（自回归 + KV Cache）](/transformer-decoder-flow.html#citation-sources-10)：[MQA](https://arxiv.org/abs/1911.02150)
- [推理专用记号](/transformer-decoder-flow.html#citation-sources-11)：[MQA](https://arxiv.org/abs/1911.02150)
- [Prefill 阶段：预填充 prompt 到 KV Cache](/transformer-decoder-flow.html#citation-sources-12)：[MQA](https://arxiv.org/abs/1911.02150)；[PagedAttention](https://arxiv.org/abs/2309.06180)
- [Decode 阶段：当前输入](/transformer-decoder-flow.html#citation-sources-13)：[MQA](https://arxiv.org/abs/1911.02150)
- [一个 Decoder Block（以第 $i$ 层为例）](/transformer-decoder-flow.html#citation-sources-14)：[Transformer](https://arxiv.org/abs/1706.03762)；[RoPE](https://arxiv.org/abs/2104.09864)；[MQA](https://arxiv.org/abs/1911.02150)；[SwiGLU](https://arxiv.org/abs/2002.05202)
- [重复 $N$ 个 Decoder Block](/transformer-decoder-flow.html#citation-sources-15)：[MQA](https://arxiv.org/abs/1911.02150)；[Transformer](https://arxiv.org/abs/1706.03762)
- [输出 logits + 采样策略](/transformer-decoder-flow.html#citation-sources-16)：[Transformer](https://arxiv.org/abs/1706.03762)
- [变体：GQA / MQA —— 压缩 KV Cache 的关键](/transformer-decoder-flow.html#citation-sources-17)：[GQA](https://arxiv.org/abs/2305.13245)；[MQA](https://arxiv.org/abs/1911.02150)
- [KV Cache 显存核算（部署关键指标）](/transformer-decoder-flow.html#citation-sources-18)：[GQA](https://arxiv.org/abs/2305.13245)；[MQA](https://arxiv.org/abs/1911.02150)
- [⚖️  三、训练 vs 推理：核心区别](/transformer-decoder-flow.html#citation-sources-19)：[Transformer](https://arxiv.org/abs/1706.03762)；[MQA](https://arxiv.org/abs/1911.02150)
- [📦  四、全部可学习参数一览（每层）](/transformer-decoder-flow.html#citation-sources-20)：[Transformer](https://arxiv.org/abs/1706.03762)；[LayerNorm](https://arxiv.org/abs/1607.06450)
- [💻  五、全套 PyTorch 实现（与公式一一对应）](/transformer-decoder-flow.html#code)：[Transformer](https://arxiv.org/abs/1706.03762)；[RMSNorm](https://arxiv.org/abs/1910.07467)；[RoPE](https://arxiv.org/abs/2104.09864)；[SwiGLU](https://arxiv.org/abs/2002.05202)

### 强化学习面试速查手册

源文件：`content/posts/rl-interview-guide/index.html`

- [四个分布和三个检验](/rl-interview-guide.html#rl-objective-bridge)：[PPO](https://arxiv.org/abs/1707.06347)；[DPO](https://arxiv.org/abs/2305.18290)
- [阅读准备](/rl-interview-guide.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [1. 符号系统完全手册](/rl-interview-guide.html#symbols)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [第一层：环境与交互基础](/rl-interview-guide.html#symbols)：[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)
- [第二层：回报（Return）](/rl-interview-guide.html#symbols)：[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)
- [第三层：价值函数](/rl-interview-guide.html#symbols)：[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)
- [第四层：策略相关](/rl-interview-guide.html#symbols)：[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)
- [第五层：PPO 专用](/rl-interview-guide.html#symbols)：[PPO](https://arxiv.org/abs/1707.06347)；[GAE](https://arxiv.org/abs/1506.02438)
- [第六层：RLHF / DPO 专用](/rl-interview-guide.html#symbols)：[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[DPO](https://arxiv.org/abs/2305.18290)；[Human preference learning](https://arxiv.org/abs/1706.03741)
- [第七层：GRPO 专用](/rl-interview-guide.html#symbols)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)
- [符号混淆速查](/rl-interview-guide.html#symbols)：[PPO](https://arxiv.org/abs/1707.06347)；[GAE](https://arxiv.org/abs/1506.02438)；[DQN](https://arxiv.org/abs/1312.5602)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)
- [2. 核心概念与公式](/rl-interview-guide.html#core-concepts)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [MDP 五元组](/rl-interview-guide.html#core-concepts)：[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)
- [Bellman 方程](/rl-interview-guide.html#core-concepts)：[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)
- [On-Policy vs Off-Policy 分类](/rl-interview-guide.html#core-concepts)：[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[PPO](https://arxiv.org/abs/1707.06347)；[TRPO](https://arxiv.org/abs/1502.05477)；[GAE](https://arxiv.org/abs/1506.02438)；[Actor-Critic / A3C](https://arxiv.org/abs/1602.01783)；[DQN](https://arxiv.org/abs/1312.5602)；[DDPG](https://arxiv.org/abs/1509.02971)；[TD3](https://arxiv.org/abs/1802.09477)；[SAC](https://arxiv.org/abs/1801.01290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[REINFORCE](https://doi.org/10.1007/BF00992696)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)
- [3. 策略梯度（Policy Gradient）到 PPO 演进](/rl-interview-guide.html#pg-to-ppo)：[PPO](https://arxiv.org/abs/1707.06347)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)
- [演进路线图](/rl-interview-guide.html#pg-to-ppo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Step 1: REINFORCE（Williams, 1992 — 蒙特卡洛策略梯度）](/rl-interview-guide.html#pg-to-ppo)：[REINFORCE](https://doi.org/10.1007/BF00992696)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)
- [Step 2: 引入 Baseline → Advantage](/rl-interview-guide.html#pg-to-ppo)：[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)；[GAE](https://arxiv.org/abs/1506.02438)；[Actor-Critic / A3C](https://arxiv.org/abs/1602.01783)；[REINFORCE](https://doi.org/10.1007/BF00992696)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)
- [Step 3: Actor-Critic（演员-评论家方法）](/rl-interview-guide.html#pg-to-ppo)：[Actor-Critic / A3C](https://arxiv.org/abs/1602.01783)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)；[REINFORCE](https://doi.org/10.1007/BF00992696)
- [Step 4: TRPO（Trust Region Policy Optimization，信任域策略优化）](/rl-interview-guide.html#pg-to-ppo)：[TRPO](https://arxiv.org/abs/1502.05477)；[PPO](https://arxiv.org/abs/1707.06347)；[GAE](https://arxiv.org/abs/1506.02438)；[REINFORCE](https://doi.org/10.1007/BF00992696)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)
- [Step 5: PPO（Proximal Policy Optimization，近端策略优化）— 用 Clip 替代 KL](/rl-interview-guide.html#pg-to-ppo)：[PPO](https://arxiv.org/abs/1707.06347)；[TRPO](https://arxiv.org/abs/1502.05477)
- [4. PPO（Proximal Policy Optimization）完全详解](/rl-interview-guide.html#ppo-detail)：[PPO](https://arxiv.org/abs/1707.06347)
- [Clip 机制逐情况分析](/rl-interview-guide.html#ppo-detail)：[PPO](https://arxiv.org/abs/1707.06347)
- [GAE：Advantage 的实用计算方法](/rl-interview-guide.html#ppo-detail)：[GAE](https://arxiv.org/abs/1506.02438)；[PPO](https://arxiv.org/abs/1707.06347)；[Actor-Critic / A3C](https://arxiv.org/abs/1602.01783)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[REINFORCE](https://doi.org/10.1007/BF00992696)
- [PPO 完整训练循环](/rl-interview-guide.html#ppo-detail)：[PPO](https://arxiv.org/abs/1707.06347)
- [PPO 总目标函数](/rl-interview-guide.html#ppo-detail)：[PPO](https://arxiv.org/abs/1707.06347)；[CLIP](https://arxiv.org/abs/2103.00020)
- [PPO 在 RLHF 中的应用](/rl-interview-guide.html#ppo-detail)：[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[PPO](https://arxiv.org/abs/1707.06347)；[Process supervision](https://arxiv.org/abs/2305.20050)
- [5. GRPO（Group Relative Policy Optimization，组相对策略优化）详解](/rl-interview-guide.html#grpo)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)
- [动机：PPO 在 LLM 中的痛点](/rl-interview-guide.html#grpo)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[PPO](https://arxiv.org/abs/1707.06347)
- [GRPO 核心做法](/rl-interview-guide.html#grpo)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[PPO](https://arxiv.org/abs/1707.06347)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)
- [GRPO vs PPO 对比](/rl-interview-guide.html#grpo)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[PPO](https://arxiv.org/abs/1707.06347)
- [DeepSeek-R1 中的实践](/rl-interview-guide.html#grpo)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)
- [6. RLHF（Reinforcement Learning from Human Feedback，人类反馈强化学习）完整流程](/rl-interview-guide.html#rlhf)：[Human preference learning](https://arxiv.org/abs/1706.03741)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[Process supervision](https://arxiv.org/abs/2305.20050)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)
- [7. RLVR（Reinforcement Learning with Verifiable Rewards，可验证奖励强化学习）范式详解](/rl-interview-guide.html#rlvr)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)
- [什么是 RLVR？](/rl-interview-guide.html#rlvr)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)
- [RLVR 在整体知识体系中的位置](/rl-interview-guide.html#rlvr)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)
- [为什么 RLVR 突然火了？](/rl-interview-guide.html#rlvr)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)
- [RLVR 的标志性发现（DeepSeek-R1）](/rl-interview-guide.html#rlvr)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)
- [RLVR 的 Reward 设计](/rl-interview-guide.html#rlvr)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)
- [RLVR 的适用边界](/rl-interview-guide.html#rlvr)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)
- [RLVR vs RLHF 完整对比](/rl-interview-guide.html#rlvr)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[Human preference learning](https://arxiv.org/abs/1706.03741)
- [RLVR 的进阶话题](/rl-interview-guide.html#rlvr)：[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[Process supervision](https://arxiv.org/abs/2305.20050)
- [面试中怎么讲 RLVR](/rl-interview-guide.html#rlvr)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)
- [8. DPO（Direct Preference Optimization，直接偏好优化）公式推导](/rl-interview-guide.html#dpo)：[DPO](https://arxiv.org/abs/2305.18290)
- [核心洞察](/rl-interview-guide.html#dpo)：[DPO](https://arxiv.org/abs/2305.18290)
- [推导过程](/rl-interview-guide.html#dpo)：[DPO](https://arxiv.org/abs/2305.18290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)
- [为什么一个损失同时完成"打分+优化"？](/rl-interview-guide.html#dpo)：[DPO](https://arxiv.org/abs/2305.18290)
- [梯度的直觉](/rl-interview-guide.html#dpo)：[DPO](https://arxiv.org/abs/2305.18290)
- [OPD与自蒸馏：回到学生状态](/rl-interview-guide.html#opd-overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [9. Reward 设计方法论](/rl-interview-guide.html#reward)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Reward 来源的完整谱系](/rl-interview-guide.html#reward)：[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[Human preference learning](https://arxiv.org/abs/1706.03741)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[Process supervision](https://arxiv.org/abs/2305.20050)
- [Reward Shaping 的风险与理论](/rl-interview-guide.html#reward)：[Reward shaping](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf)
- [10. 算法对比总结](/rl-interview-guide.html#comparison)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [策略优化算法对比](/rl-interview-guide.html#comparison)：[PPO](https://arxiv.org/abs/1707.06347)；[TRPO](https://arxiv.org/abs/1502.05477)；[Actor-Critic / A3C](https://arxiv.org/abs/1602.01783)；[SAC](https://arxiv.org/abs/1801.01290)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[REINFORCE](https://doi.org/10.1007/BF00992696)
- [对齐算法对比](/rl-interview-guide.html#comparison)：[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)
- [如何选择？](/rl-interview-guide.html#comparison)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [算法数据使用方式对比](/rl-interview-guide.html#comparison)：[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[TRPO](https://arxiv.org/abs/1502.05477)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[REINFORCE](https://doi.org/10.1007/BF00992696)
- [演进哲学](/rl-interview-guide.html#comparison)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [11. 经典 RL 算法详解（DQN / DDPG / TD3 / SAC）](/rl-interview-guide.html#classic-rl)：[Actor-Critic / A3C](https://arxiv.org/abs/1602.01783)；[DQN](https://arxiv.org/abs/1312.5602)；[DDPG](https://arxiv.org/abs/1509.02971)；[TD3](https://arxiv.org/abs/1802.09477)；[SAC](https://arxiv.org/abs/1801.01290)
- [DQN — Deep Q-Network (Mnih et al., 2015)](/rl-interview-guide.html#classic-rl)：[DQN](https://arxiv.org/abs/1312.5602)；[DDPG](https://arxiv.org/abs/1509.02971)；[TD3](https://arxiv.org/abs/1802.09477)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)
- [DDPG — Deep Deterministic Policy Gradient (Lillicrap et al., 2016)](/rl-interview-guide.html#classic-rl)：[DDPG](https://arxiv.org/abs/1509.02971)；[Actor-Critic / A3C](https://arxiv.org/abs/1602.01783)；[DQN](https://arxiv.org/abs/1312.5602)
- [TD3 — Twin Delayed DDPG (Fujimoto et al., 2018)](/rl-interview-guide.html#classic-rl)：[TD3](https://arxiv.org/abs/1802.09477)；[DDPG](https://arxiv.org/abs/1509.02971)
- [SAC — Soft Actor-Critic (Haarnoja et al., 2018)](/rl-interview-guide.html#classic-rl)：[SAC](https://arxiv.org/abs/1801.01290)；[Actor-Critic / A3C](https://arxiv.org/abs/1602.01783)；[DDPG](https://arxiv.org/abs/1509.02971)；[TD3](https://arxiv.org/abs/1802.09477)
- [四算法对比总结](/rl-interview-guide.html#classic-rl)：[DQN](https://arxiv.org/abs/1312.5602)；[DDPG](https://arxiv.org/abs/1509.02971)；[TD3](https://arxiv.org/abs/1802.09477)；[SAC](https://arxiv.org/abs/1801.01290)
- [为什么 LLM 对齐用 PPO/GRPO 而不是这些？](/rl-interview-guide.html#classic-rl)：[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[DQN](https://arxiv.org/abs/1312.5602)；[DDPG](https://arxiv.org/abs/1509.02971)；[TD3](https://arxiv.org/abs/1802.09477)；[SAC](https://arxiv.org/abs/1801.01290)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[vLLM official docs](https://docs.vllm.ai/en/latest/)
- [运行状态与现代训练系统](/rl-interview-guide.html#harness-overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [13. 高频面试问答](/rl-interview-guide.html#faq)：[PPO](https://arxiv.org/abs/1707.06347)；[TRPO](https://arxiv.org/abs/1502.05477)；[GAE](https://arxiv.org/abs/1506.02438)；[Actor-Critic / A3C](https://arxiv.org/abs/1602.01783)；[DQN](https://arxiv.org/abs/1312.5602)；[DDPG](https://arxiv.org/abs/1509.02971)；[SAC](https://arxiv.org/abs/1801.01290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[Human preference learning](https://arxiv.org/abs/1706.03741)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[Process supervision](https://arxiv.org/abs/2305.20050)；[REINFORCE](https://doi.org/10.1007/BF00992696)；[Reward shaping](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf)；[DPO 原论文](https://arxiv.org/abs/2305.18290)

### Agent Harness 深度解析

源文件：`content/posts/agent-harness-guide/index.html`

- [同一条轨迹，连接执行、记忆与训练](/agent-harness-guide.html#system-contract-bridge)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [阅读准备](/agent-harness-guide.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [01  什么是 Agent Harness](/agent-harness-guide.html#what)：[verl](https://verl.readthedocs.io/en/latest/)；[ROLL](https://github.com/alibaba/ROLL)；[RAGEN / StarPO](https://arxiv.org/abs/2504.20073)
- [训练 Harness 的五大核心组件](/agent-harness-guide.html#what)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [02  四层架构设计](/agent-harness-guide.html#arch)：[PagedAttention](https://arxiv.org/abs/2309.06180)；[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[PyTorch FSDP2](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[Ray](https://docs.ray.io/en/latest/)
- [层间接口设计](/agent-harness-guide.html#arch)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [异步执行接口与训练对齐](/agent-harness-guide.html#rollout-overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [04  工具编排系统](/agent-harness-guide.html#tools)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [BaseTool 抽象](/agent-harness-guide.html#tools)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [三种工具 Runtime](/agent-harness-guide.html#tools)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [热插拔机制](/agent-harness-guide.html#tools)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [工具 Scale 到 100+ 的解决方案](/agent-harness-guide.html#tools)：[RAG](https://arxiv.org/abs/2005.11401)
- [容错机制](/agent-harness-guide.html#tools)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [05  Sandbox 沙箱设计](/agent-harness-guide.html#sandbox)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [两阶段隔离策略](/agent-harness-guide.html#sandbox)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Sandbox Pool 资源管理](/agent-harness-guide.html#sandbox)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [电商场景的 Sandbox 安全需求](/agent-harness-guide.html#sandbox)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [06  Reward 工程](/agent-harness-guide.html#reward)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [两层 Reward 架构](/agent-harness-guide.html#reward)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [防 Reward Hacking 五重机制](/agent-harness-guide.html#reward)：[Process supervision](https://arxiv.org/abs/2305.20050)
- [训练目标与执行轨迹的边界](/agent-harness-guide.html#grpo-overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [08  Token-Text 映射问题](/agent-harness-guide.html#mapping)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [问题本质](/agent-harness-guide.html#mapping)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [解决方案：Generation Mask](/agent-harness-guide.html#mapping)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Agent-R1 的 Step-Level MDP 方案](/agent-harness-guide.html#mapping)：[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[arXiv:2511.14460](https://arxiv.org/abs/2511.14460)
- [框架职责与编排关系](/agent-harness-guide.html#frameworks-overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [ROLL vs VERL：编排理念对比](/agent-harness-guide.html#frameworks)：[vLLM official docs](https://docs.vllm.ai/en/latest/)；[verl](https://verl.readthedocs.io/en/latest/)；[ROLL](https://github.com/alibaba/ROLL)
- [ROLL 与 Ray 的层次关系](/agent-harness-guide.html#frameworks)：[PyTorch FSDP2](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[ROLL](https://github.com/alibaba/ROLL)；[Ray](https://docs.ray.io/en/latest/)
- [从执行协议交接到训练阶段](/agent-harness-guide.html#pipeline-overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [11  常见失败模式与对策](/agent-harness-guide.html#failures)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [训练阶段的三段危机](/agent-harness-guide.html#failures)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [生产环境失败模式](/agent-harness-guide.html#failures)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [RAGEN 的 Echo Trap 现象](/agent-harness-guide.html#failures)：[RAGEN / StarPO](https://arxiv.org/abs/2504.20073)
- [12  Agent 生产化关键问题](/agent-harness-guide.html#production)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [三层 Guardrails 设计](/agent-harness-guide.html#production)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [可观测性三层](/agent-harness-guide.html#production)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [13  前沿进展（2024-2026）](/agent-harness-guide.html#frontier)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Agentic RL 四大流派](/agent-harness-guide.html#frontier)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[Process supervision](https://arxiv.org/abs/2305.20050)；[verl](https://verl.readthedocs.io/en/latest/)；[DAPO](https://arxiv.org/abs/2503.14476)；[RAGEN / StarPO](https://arxiv.org/abs/2504.20073)
- [Agent Reasoning vs LLM Reasoning](/agent-harness-guide.html#frontier)：[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[HumanEval](https://arxiv.org/abs/2107.03374)；[arXiv:2504.13837](https://arxiv.org/abs/2504.13837)
- [关键论文速查](/agent-harness-guide.html#frontier)：[Process supervision](https://arxiv.org/abs/2305.20050)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[verl](https://verl.readthedocs.io/en/latest/)；[ROLL](https://github.com/alibaba/ROLL)；[Ray](https://docs.ray.io/en/latest/)；[2501.12948](https://arxiv.org/abs/2501.12948)；[2402.03300](https://arxiv.org/abs/2402.03300)；[2409.19256](https://arxiv.org/abs/2409.19256)；[2504.20073](https://arxiv.org/abs/2504.20073)；[2506.06122](https://arxiv.org/abs/2506.06122)；[2511.14460](https://arxiv.org/abs/2511.14460)；[2509.01055](https://arxiv.org/abs/2509.01055)；[2503.20783](https://arxiv.org/abs/2503.20783)；[2502.01456](https://arxiv.org/abs/2502.01456)；[2503.19470](https://arxiv.org/abs/2503.19470)
- [14  实战案例：ProtAgent](/agent-harness-guide.html#case)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)
- [系统架构](/agent-harness-guide.html#case)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [关键数据](/agent-harness-guide.html#case)：[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)
- [YAML Skill 路由](/agent-harness-guide.html#case)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [15  课程实验：智能体个体模拟](/agent-harness-guide.html#lab)：[Generative Agents](https://arxiv.org/abs/2304.03442)
- [实验概览](/agent-harness-guide.html#lab)：[DPO](https://arxiv.org/abs/2305.18290)
- [Memory 检索公式](/agent-harness-guide.html#lab)：[Generative Agents](https://arxiv.org/abs/2304.03442)
- [四维评估体系（LLM-as-Judge）](/agent-harness-guide.html#lab)：[DPO](https://arxiv.org/abs/2305.18290)
- [16  Codex 实例：一次任务如何运行](/agent-harness-guide.html#codex-loop)：[openai/codex · c2c1ebb](https://github.com/openai/codex/tree/c2c1ebba0a7985ebee065c5492233a843b84c4c6)
- [沿着一次测试修复读源码](/agent-harness-guide.html#codex-loop)：[发现规则](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/agents_md.rs#L126-L274)；[增量注入](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/context/world_state/agents_md.rs#L44-L79)；[循环与继续条件](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/session/turn.rs#L650-L805)；[工具路由](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/tools/router.rs#L267-L435)；[截断边界](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/context_manager/history.rs#L628-L640)；[历史规范化](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/context_manager/history.rs#L1185-L1202)
- [17  上下文管理：压缩、换窗与恢复](/agent-harness-guide.html#codex-context)：[分支入口](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/session/turn.rs#L1687-L1744)；[本地交接 prompt](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/prompts/templates/compact/prompt.md)；[换窗入口](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/compact_token_budget.rs#L55-L61)；[重建窗口](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/session/mod.rs#L5459-L5508)；[环境不受影响](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/tools/handlers/new_context_window_spec.rs#L8-L18)；[feature 状态](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/features/src/lib.rs#L2265-L2275)；[实验启用条件](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/session/token_budget.rs#L22-L55)；[模型默认值](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/session/token_budget.rs#L134-L173)
- [换窗前留下什么，换窗后怎样找回？](/agent-harness-guide.html#codex-context)：[工具注册](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/ext/history-notes/src/tools.rs#L87-L100)；[读取与搜索合同](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/ext/history-notes/src/requests.rs#L81-L238)；[OpenAI Codex 源码](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/session/mod.rs#L5478-L5487)；[Apache-2.0](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/LICENSE)；[默认计算](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/protocol/src/openai_models.rs#L579-L591)；[实际预算](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/session/context_window.rs)；[hint 客户端](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/ext/history-notes/src/extension.rs#L31-L140)；[窗口元数据](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/context/token_budget_context.rs#L33-L107)；[一致性约定](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/ext/history-notes/src/requests.rs#L1-L24)；[串行写入](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/ext/history-notes/src/tools.rs#L94-L100)
- [18  跨会话记忆：提炼、整理与读取](/agent-harness-guide.html#codex-memory)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [源码真正实现了什么？](/agent-harness-guide.html#codex-memory)：[启动与门控](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/memories/write/src/start.rs#L20-L102)；[提炼调度](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/memories/write/src/phase1.rs#L48-L90)；[输出脱敏](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/memories/write/src/phase1_output.rs#L33-L55)；[筛选与排序](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/state/src/runtime/memories.rs#L445-L500)；[整理流程](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/memories/write/src/phase2.rs#L53-L184)；[读取与注入](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/ext/memories/src/prompts.rs#L31-L63)；[V2 使用指引](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/ext/memories/templates/memories/read_path_v2.md)；[两版输出合同](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/memories/write/src/phase1_output.rs)；[V1 模板](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/memories/write/templates/memories/consolidation.md)；[V2 模板](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/memories/write/templates/memories/consolidation_v2.md)；[新 profile 选择](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/core/src/config/mod.rs#L3754-L3767)；[feature 状态](https://github.com/openai/codex/blob/c2c1ebba0a7985ebee065c5492233a843b84c4c6/codex-rs/features/src/lib.rs#L1460-L1464)

### 分布式训练指南

源文件：`content/posts/distributed-training-guide/index.html`

- [从框架速查到工业集群方案](/distributed-training-guide.html#cluster-design-bridge)：[ZeRO](https://arxiv.org/abs/1910.02054)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[ZeRO](https://arxiv.org/abs/1910.02054v3)；[MCore core_v0.14.0分组源码](https://github.com/NVIDIA/Megatron-LM/blob/23e00ed0963c35382dfe8a5a94fb3cda4d21e133/megatron/core/parallel_state.py)
- [阅读准备](/distributed-training-guide.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [01  概述](/distributed-training-guide.html#overview)：[ZeRO](https://arxiv.org/abs/1910.02054)；[FSDP](https://arxiv.org/abs/2304.11277)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[Megatron parallelism](https://arxiv.org/abs/2104.04473)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[Accelerate](https://huggingface.co/docs/accelerate/usage_guides/fsdp)
- [02  DeepSpeed](/distributed-training-guide.html#deepspeed)：[ZeRO](https://arxiv.org/abs/1910.02054)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[ZeRO-Infinity](https://arxiv.org/abs/2104.07857)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)
- [2.1 ZeRO 三阶段](/distributed-training-guide.html#deepspeed)：[ZeRO](https://arxiv.org/abs/1910.02054)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)
- [2.2 安装与配置](/distributed-training-guide.html#deepspeed)：[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[ZeRO](https://arxiv.org/abs/1910.02054)
- [2.3 与 HuggingFace 集成](/distributed-training-guide.html#deepspeed)：[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)
- [2.4 启动命令](/distributed-training-guide.html#deepspeed)：[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)
- [2.5 ZeRO-Offload（CPU/NVMe 卸载）](/distributed-training-guide.html#deepspeed)：[ZeRO-Offload](https://arxiv.org/abs/2101.06840)；[ZeRO-Infinity](https://arxiv.org/abs/2104.07857)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)
- [03  FSDP](/distributed-training-guide.html#fsdp)：[FSDP](https://arxiv.org/abs/2304.11277)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[Accelerate](https://huggingface.co/docs/accelerate/usage_guides/fsdp)
- [3.1 分片策略](/distributed-training-guide.html#fsdp)：[FSDP](https://arxiv.org/abs/2304.11277)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)
- [3.2 PyTorch 原生 API](/distributed-training-guide.html#fsdp)：[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)
- [3.3 Accelerate 集成（最简洁）](/distributed-training-guide.html#fsdp)：[Accelerate](https://huggingface.co/docs/accelerate/usage_guides/fsdp)
- [3.4 FSDP2（PyTorch 2.4+）](/distributed-training-guide.html#fsdp)：[PyTorch FSDP2](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)
- [04  Megatron-LM](/distributed-training-guide.html#megatron)：[Megatron-LM](https://arxiv.org/abs/1909.08053)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)
- [4.1 六大并行策略](/distributed-training-guide.html#megatron)：[Megatron parallelism](https://arxiv.org/abs/2104.04473)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)
- [4.2 安装](/distributed-training-guide.html#megatron)：[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)
- [4.3 预训练启动命令](/distributed-training-guide.html#megatron)：[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)
- [4.4 并行策略详解](/distributed-training-guide.html#megatron)：[Megatron parallelism](https://arxiv.org/abs/2104.04473)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[LayerNorm](https://arxiv.org/abs/1607.06450)
- [4.5 并行策略组合建议](/distributed-training-guide.html#megatron)：[Megatron parallelism](https://arxiv.org/abs/2104.04473)
- [4.6 Checkpoint 转换（HF ↔ Megatron）](/distributed-training-guide.html#megatron)：[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[Megatron-LM](https://arxiv.org/abs/1909.08053)
- [4.7 Megatron 独有优化](/distributed-training-guide.html#megatron)：[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[Megatron-LM](https://arxiv.org/abs/1909.08053)
- [05  选型决策](/distributed-training-guide.html#selection)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [5.1 按模型规模](/distributed-training-guide.html#selection)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [5.2 按场景选择](/distributed-training-guide.html#selection)：[Transformer](https://arxiv.org/abs/1706.03762)；[LoRA](https://arxiv.org/abs/2106.09685)；[ZeRO](https://arxiv.org/abs/1910.02054)；[ZeRO-Offload](https://arxiv.org/abs/2101.06840)；[ZeRO-Infinity](https://arxiv.org/abs/2104.07857)；[FSDP](https://arxiv.org/abs/2304.11277)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[Accelerate](https://huggingface.co/docs/accelerate/usage_guides/fsdp)
- [5.3 性能对比（参考值）](/distributed-training-guide.html#selection)：[ZeRO](https://arxiv.org/abs/1910.02054)；[FSDP](https://arxiv.org/abs/2304.11277)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)
- [5.4 最佳实践：分阶段组合](/distributed-training-guide.html#selection)：[ZeRO](https://arxiv.org/abs/1910.02054)；[FSDP](https://arxiv.org/abs/2304.11277)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[DPO](https://arxiv.org/abs/2305.18290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[TRL](https://huggingface.co/docs/trl/index)
- [06  常见问题与排查](/distributed-training-guide.html#troubleshooting)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [6.1 显存 OOM](/distributed-training-guide.html#troubleshooting)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [6.2 训练速度慢](/distributed-training-guide.html#troubleshooting)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [6.3 Loss 不收敛 / NaN](/distributed-training-guide.html#troubleshooting)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [6.4 多机通信问题](/distributed-training-guide.html#troubleshooting)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [07  完整示例：LLaMA-2 7B LoRA 微调](/distributed-training-guide.html#example)：[LoRA](https://arxiv.org/abs/2106.09685)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)
- [DeepSpeed 配置 (ds_lora_config.json)](/distributed-training-guide.html#example)：[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)
- [训练脚本](/distributed-training-guide.html#example)：[LoRA](https://arxiv.org/abs/2106.09685)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[FSDP](https://arxiv.org/abs/2304.11277)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)

### LLM 算法岗面试题库

源文件：`content/posts/llm-interview-bank/index.html`

- [阅读准备与答案覆盖](/llm-interview-bank.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [章节导航](/llm-interview-bank.html#citation-sources-2)：[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[RAG](https://arxiv.org/abs/2005.11401)
- [📊 题库概览 470 道题 · 155 题解](/llm-interview-bank.html#sec-overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [使用说明](/llm-interview-bank.html#sec-overview)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [核心准备建议（按优先级排序）](/llm-interview-bank.html#sec-overview)：[RMSNorm](https://arxiv.org/abs/1910.07467)；[RoPE](https://arxiv.org/abs/2104.09864)；[CLIP](https://arxiv.org/abs/2103.00020)；[LLaVA](https://arxiv.org/abs/2304.08485)；[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[RAGEN / StarPO](https://arxiv.org/abs/2504.20073)
- [1 LLM 八股 ~70 题](/llm-interview-bank.html#sec-llm)：[Transformer](https://arxiv.org/abs/1706.03762)；[LayerNorm](https://arxiv.org/abs/1607.06450)；[RMSNorm](https://arxiv.org/abs/1910.07467)；[RoPE](https://arxiv.org/abs/2104.09864)；[SwiGLU](https://arxiv.org/abs/2002.05202)；[GQA](https://arxiv.org/abs/2305.13245)；[MQA](https://arxiv.org/abs/1911.02150)；[FlashAttention](https://arxiv.org/abs/2205.14135)；[LoRA](https://arxiv.org/abs/2106.09685)；[QLoRA](https://arxiv.org/abs/2305.14314)；[ZeRO](https://arxiv.org/abs/1910.02054)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[Speculative Decoding](https://arxiv.org/abs/2211.17192)；[Multi-Token Prediction](https://arxiv.org/abs/2404.19737)；[Chinchilla](https://arxiv.org/abs/2203.15556)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[Human preference learning](https://arxiv.org/abs/1706.03741)；[RAG](https://arxiv.org/abs/2005.11401)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[YaRN](https://arxiv.org/abs/2309.00071v3)；[LongRoPE](https://arxiv.org/abs/2402.13753v1)
- [2 RLHF & 对齐 ~45 题](/llm-interview-bank.html#sec-rlhf)：[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[TRPO](https://arxiv.org/abs/1502.05477)；[GAE](https://arxiv.org/abs/1506.02438)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[Process supervision](https://arxiv.org/abs/2305.20050)；[REINFORCE](https://doi.org/10.1007/BF00992696)
- [3 RL 算法 ~40 题](/llm-interview-bank.html#sec-rl)：[FSDP](https://arxiv.org/abs/2304.11277)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[TRPO](https://arxiv.org/abs/1502.05477)；[GAE](https://arxiv.org/abs/1506.02438)；[Actor-Critic / A3C](https://arxiv.org/abs/1602.01783)；[DQN](https://arxiv.org/abs/1312.5602)；[SAC](https://arxiv.org/abs/1801.01290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[Process supervision](https://arxiv.org/abs/2305.20050)；[REINFORCE](https://doi.org/10.1007/BF00992696)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[Reward shaping](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[verl](https://verl.readthedocs.io/en/latest/)；[Ray](https://docs.ray.io/en/latest/)；[OpenRLHF](https://github.com/OpenRLHF/OpenRLHF)；[TRL](https://huggingface.co/docs/trl/index)；[GSPO](https://arxiv.org/abs/2507.18071)；[DAPO](https://arxiv.org/abs/2503.14476)
- [4 Agentic RL ⭐ ~50 题](/llm-interview-bank.html#sec-agentic-rl)：[Process supervision](https://arxiv.org/abs/2305.20050)
- [⭐ 重要程度](/llm-interview-bank.html#sec-agentic-rl)：[PagedAttention](https://arxiv.org/abs/2309.06180)；[FSDP](https://arxiv.org/abs/2304.11277)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[PPO](https://arxiv.org/abs/1707.06347)；[GAE](https://arxiv.org/abs/1506.02438)；[SAC](https://arxiv.org/abs/1801.01290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[Human preference learning](https://arxiv.org/abs/1706.03741)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[Process supervision](https://arxiv.org/abs/2305.20050)；[SWE-bench](https://arxiv.org/abs/2310.06770)；[MDP / Bellman](http://incompleteideas.net/book/the-book-2nd.html)；[Reward shaping](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[verl](https://verl.readthedocs.io/en/latest/)；[Ray](https://docs.ray.io/en/latest/)；[OpenRLHF](https://github.com/OpenRLHF/OpenRLHF)；[TRL](https://huggingface.co/docs/trl/index)；[DAPO](https://arxiv.org/abs/2503.14476)；[RAGEN / StarPO](https://arxiv.org/abs/2504.20073)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[k1.5](https://arxiv.org/abs/2501.12599v4)；[R1-Searcher](https://arxiv.org/abs/2503.05592v2)；[ReTool](https://arxiv.org/abs/2504.11536v2)；[ToolRL](https://arxiv.org/abs/2504.13958v1)
- [5 多模态 / VLM ⭐ ~70 题](/llm-interview-bank.html#sec-vlm)：[Transformer](https://arxiv.org/abs/1706.03762)；[RoPE](https://arxiv.org/abs/2104.09864)；[Chameleon](https://arxiv.org/abs/2405.09818)；[SigLIP](https://arxiv.org/abs/2303.15343)；[ViT](https://arxiv.org/abs/2010.11929)；[LLaVA](https://arxiv.org/abs/2304.08485)；[LLaVA-1.5](https://arxiv.org/abs/2310.03744)；[LLaVA-OneVision](https://arxiv.org/abs/2408.03326)；[BLIP-2](https://arxiv.org/abs/2301.12597)；[Flamingo](https://arxiv.org/abs/2204.14198)；[Qwen2-VL](https://arxiv.org/abs/2409.12191)；[Qwen2.5-VL](https://arxiv.org/abs/2502.13923)；[Qwen3-VL](https://arxiv.org/abs/2511.21631)；[DeepSeek-VL2](https://arxiv.org/abs/2412.10302)；[MMMU](https://arxiv.org/abs/2311.16502)；[MMBench](https://arxiv.org/abs/2307.06281)；[DPO](https://arxiv.org/abs/2305.18290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)
- [6 Agent 智能体 ~40 题](/llm-interview-bank.html#sec-agent)：[ReAct](https://arxiv.org/abs/2210.03629)；[Reflexion](https://arxiv.org/abs/2303.11366)；[Tree of Thoughts](https://arxiv.org/abs/2305.10601)；[WebArena](https://arxiv.org/abs/2307.13854)；[OSWorld](https://arxiv.org/abs/2404.07972)；[AgentBench](https://arxiv.org/abs/2308.03688)；[GAIA](https://arxiv.org/abs/2311.12983)；[Reflexion](https://arxiv.org/abs/2303.11366v1)；[MemGPT](https://arxiv.org/abs/2310.08560v2)
- [7 RAG 检索增强 ~30 题](/llm-interview-bank.html#sec-rag)：[RAG](https://arxiv.org/abs/2005.11401)；[Self-RAG](https://arxiv.org/abs/2310.11511)；[RAGAS](https://arxiv.org/abs/2309.15217)；[BM25](https://www.nowpublishers.com/article/Details/INR-019)；[RRF](https://doi.org/10.1145/1571941.1572114)；[原始RAG](https://arxiv.org/abs/2005.11401v4)；[Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [8 推理与工程 ~35 题](/llm-interview-bank.html#sec-infra)：[Transformer](https://arxiv.org/abs/1706.03762)；[GQA](https://arxiv.org/abs/2305.13245)；[MQA](https://arxiv.org/abs/1911.02150)；[FlashAttention](https://arxiv.org/abs/2205.14135)；[PagedAttention](https://arxiv.org/abs/2309.06180)；[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[GPTQ](https://arxiv.org/abs/2210.17323)；[AWQ](https://arxiv.org/abs/2306.00978)；[LoRA](https://arxiv.org/abs/2106.09685)；[QLoRA](https://arxiv.org/abs/2305.14314)；[ZeRO](https://arxiv.org/abs/1910.02054)；[FSDP](https://arxiv.org/abs/2304.11277)；[Megatron-LM](https://arxiv.org/abs/1909.08053)；[Speculative Decoding](https://arxiv.org/abs/2211.17192)；[PyTorch FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html)；[DeepSpeed official docs](https://www.deepspeed.ai/docs/config-json/)；[Megatron Core](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[TensorRT-LLM](https://nvidia.github.io/TensorRT-LLM/)；[Medusa](https://arxiv.org/abs/2401.10774v3)；[EAGLE](https://arxiv.org/abs/2401.15077v3)；[Lookahead](https://arxiv.org/abs/2402.02057v1)
- [9 手撕代码 ~35 题](/llm-interview-bank.html#sec-code)：[LayerNorm](https://arxiv.org/abs/1607.06450)；[RMSNorm](https://arxiv.org/abs/1910.07467)；[RoPE](https://arxiv.org/abs/2104.09864)；[SwiGLU](https://arxiv.org/abs/2002.05202)；[GQA](https://arxiv.org/abs/2305.13245)；[MQA](https://arxiv.org/abs/1911.02150)；[FlashAttention](https://arxiv.org/abs/2205.14135)；[LoRA](https://arxiv.org/abs/2106.09685)；[ViT](https://arxiv.org/abs/2010.11929)；[LLaVA](https://arxiv.org/abs/2304.08485)；[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[GAE](https://arxiv.org/abs/1506.02438)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[AIR-hl/llm-interview-code](https://github.com/AIR-hl/llm-interview-code)；[ckd0817/LLM-Interview-Code](https://github.com/ckd0817/LLM-Interview-Code)；[datawhalechina/happy-llm](https://github.com/datawhalechina/happy-llm)
- [10 评估与系统设计 ~30 题](/llm-interview-bank.html#sec-eval)：[RAG](https://arxiv.org/abs/2005.11401)；[MMLU](https://arxiv.org/abs/2009.03300)；[GSM8K](https://arxiv.org/abs/2110.14168)；[HumanEval](https://arxiv.org/abs/2107.03374)；[GPQA](https://arxiv.org/abs/2311.12022)；[WebArena](https://arxiv.org/abs/2307.13854)；[OSWorld](https://arxiv.org/abs/2404.07972)；[AgentBench](https://arxiv.org/abs/2308.03688)；[GAIA](https://arxiv.org/abs/2311.12983)
- [11 前沿与开放题 ~25 题](/llm-interview-bank.html#sec-frontier)：[Transformer](https://arxiv.org/abs/1706.03762)
- [📚 来源汇总 & 持续更新建议](/llm-interview-bank.html#sec-sources)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [本题库主要参考来源](/llm-interview-bank.html#sec-sources)：[datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents)；[AIR-hl/llm-interview-code](https://github.com/AIR-hl/llm-interview-code)；[ckd0817/LLM-Interview-Code](https://github.com/ckd0817/LLM-Interview-Code)；[adongwanai/AgentGuide](https://github.com/adongwanai/AgentGuide)；[0voice/Campus_recruitment_interview_questions](https://github.com/0voice/Campus_recruitment_interview_questions)；[KalyanKS-NLP/LLM-Interview-Questions-and-Answers-Hub](https://github.com/KalyanKS-NLP/LLM-Interview-Questions-and-Answers-Hub)；[yang19527/AwesomeInterview](https://github.com/yang19527/AwesomeInterview)；[MoonOut 博客园 · LLM 八股系列](https://www.cnblogs.com/moonout/)；[小林 coding · 530+ 大模型面试题](https://xiaolincoding.com/other/ai.html)；[Bojie Li · 大模型面试 200 问](https://01.me/2025/04/llm-interview-questions/)；[知乎 · 2026 大模型 100+ 题](https://zhuanlan.zhihu.com/p/1981387722473116577)；[CSDN · 字节大模型面经汇总](https://blog.csdn.net/qq_45717425/article/details/160315245)；[MoonOut · 强化学习与 RLHF](https://www.cnblogs.com/moonout/p/19749191)；[牛客网 · 多模态大模型话题](https://www.nowcoder.com/creation/subject/9721c2c563ce480e8c7ba19ee9edcd89)；[掘金 · RLHF 与 DPO 本质区别](https://juejin.cn/post/7586892413890936878)；[阿里云 · 大模型面试宝典](https://developer.aliyun.com/article/1704733)；[Hello-Agents 第十一章 · Agentic-RL](https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter11/%E7%AC%AC%E5%8D%81%E4%B8%80%E7%AB%A0%20Agentic-RL.md)；[2025 Agent RL 多轮 planning 综述](https://zhuanlan.zhihu.com/p/1902381952998281700)；[火山引擎 · Agentic RL 综述](https://developer.volcengine.com/articles/7560645235202588699)；[智源 · Agentic 强化学习全景综述](https://hub.baai.ac.cn/view/49404)；[从 LLaVA 到 Qwen3-VL 演进](https://zhuanlan.zhihu.com/p/1963658684765833212)；[Qwen-VL 系列 M-RoPE 详解](https://blog.csdn.net/v_JULY_v/article/details/145560246)；[VLM 高分辨率/多图/视频处理](https://zhuanlan.zhihu.com/p/1954686463947020259)
- [持续更新建议](/llm-interview-bank.html#sec-sources)：[DAPO](https://arxiv.org/abs/2503.14476)
- [配套学习材料（本仓库内）](/llm-interview-bank.html#sec-sources)：[Transformer](https://arxiv.org/abs/1706.03762)；[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)

### VLM 核心知识与面试问答

源文件：`content/posts/vlm-knowledge-interview/index.html`

- [视觉token如何进入GUI Agent链路](/vlm-knowledge-interview.html#vlm-agent-bridge)：[WebArena](https://arxiv.org/abs/2307.13854)；[OSWorld](https://arxiv.org/abs/2404.07972)；[CLIP](https://arxiv.org/abs/2103.00020)；[SigLIP](https://arxiv.org/abs/2303.15343)；[LLaVA](https://arxiv.org/abs/2304.08485)
- [阅读准备](/vlm-knowledge-interview.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [一、VLM 核心知识体系](/vlm-knowledge-interview.html#sec1)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [1.1 视觉编码器 (Visual Encoder)](/vlm-knowledge-interview.html#sec1-1)：[ViT](https://arxiv.org/abs/2010.11929)；[CLIP](https://arxiv.org/abs/2103.00020)；[SigLIP](https://arxiv.org/abs/2303.15343)；[EVA-02](https://arxiv.org/abs/2303.11331)；[Transformer](https://arxiv.org/abs/1706.03762)；[RoPE](https://arxiv.org/abs/2104.09864)；[SwiGLU](https://arxiv.org/abs/2002.05202)；[LLaVA](https://arxiv.org/abs/2304.08485)；[PaLI](https://arxiv.org/abs/2209.06794)
- [1.2 VLM 主流架构](/vlm-knowledge-interview.html#sec1-2)：[LLaVA](https://arxiv.org/abs/2304.08485)；[Flamingo](https://arxiv.org/abs/2204.14198)；[PaLI](https://arxiv.org/abs/2209.06794)；[CoCa](https://arxiv.org/abs/2205.01917)
- [1.3 视觉-语言对齐 (Visual-Language Alignment)](/vlm-knowledge-interview.html#sec1-3)：[LLaVA-1.5](https://arxiv.org/abs/2310.03744)；[BLIP-2](https://arxiv.org/abs/2301.12597)；[Flamingo](https://arxiv.org/abs/2204.14198)；[Honeybee](https://arxiv.org/abs/2312.06742)；[Qwen2-VL](https://arxiv.org/abs/2409.12191)；[ViT](https://arxiv.org/abs/2010.11929)；[LLaVA](https://arxiv.org/abs/2304.08485)；[InstructBLIP](https://arxiv.org/abs/2305.06500)
- [1.4 训练阶段 (Training Stages)](/vlm-knowledge-interview.html#sec1-4)：[LLaVA](https://arxiv.org/abs/2304.08485)；[LLaVA-1.5](https://arxiv.org/abs/2310.03744)；[ViT](https://arxiv.org/abs/2010.11929)；[DPO](https://arxiv.org/abs/2305.18290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)
- [1.5 分辨率处理 (Resolution Handling)](/vlm-knowledge-interview.html#sec1-5)：[Qwen2-VL](https://arxiv.org/abs/2409.12191)；[Qwen2.5-VL](https://arxiv.org/abs/2502.13923)；[RoPE](https://arxiv.org/abs/2104.09864)
- [1.6 Mixture-of-Experts (MoE) 在 VLM 中的应用](/vlm-knowledge-interview.html#sec1-6)：[Qwen3-VL](https://arxiv.org/abs/2511.21631)；[DeepSeek-VL2](https://arxiv.org/abs/2412.10302)
- [二、2025-2026 最新进展](/vlm-knowledge-interview.html#sec2)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [2.1 重要模型发布](/vlm-knowledge-interview.html#sec2-1)：[Qwen3-VL](https://arxiv.org/abs/2511.21631)；[InternVL3](https://arxiv.org/abs/2504.10479)；[InternVL3.5](https://arxiv.org/abs/2508.18265)；[LLaVA-OneVision](https://arxiv.org/abs/2408.03326)；[DeepSeek-VL2](https://arxiv.org/abs/2412.10302)；[ViT](https://arxiv.org/abs/2010.11929)；[Qwen2.5-VL](https://arxiv.org/abs/2502.13923)；[MMMU](https://arxiv.org/abs/2311.16502)；[MMMU-Pro](https://arxiv.org/abs/2409.02813)；[GSPO](https://arxiv.org/abs/2507.18071)
- [2.2 架构创新](/vlm-knowledge-interview.html#sec2-2)：[Qwen3-VL](https://arxiv.org/abs/2511.21631)；[InternVL3.5](https://arxiv.org/abs/2508.18265)；[Chameleon](https://arxiv.org/abs/2405.09818)；[RoPE](https://arxiv.org/abs/2104.09864)；[ViT](https://arxiv.org/abs/2010.11929)；[GSPO](https://arxiv.org/abs/2507.18071)
- [2.3 训练范式变化](/vlm-knowledge-interview.html#sec2-3)：[Qwen3-VL](https://arxiv.org/abs/2511.21631)；[InternVL3.5](https://arxiv.org/abs/2508.18265)；[OPA-DPO](https://arxiv.org/abs/2501.09695)；[Scaling Laws](https://arxiv.org/abs/2001.08361)；[ViT](https://arxiv.org/abs/2010.11929)；[InternVL3](https://arxiv.org/abs/2504.10479)；[DPO](https://arxiv.org/abs/2305.18290)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)
- [2.4 Benchmark 趋势](/vlm-knowledge-interview.html#sec2-4)：[MMMU](https://arxiv.org/abs/2311.16502)；[MMMU-Pro](https://arxiv.org/abs/2409.02813)；[MathVista](https://arxiv.org/abs/2310.02255)；[DocVQA](https://arxiv.org/abs/2007.00398)；[ChartQA](https://arxiv.org/abs/2203.10244)；[MMBench](https://arxiv.org/abs/2307.06281)；[Video-MME](https://arxiv.org/abs/2405.21075)；[Qwen3-VL](https://arxiv.org/abs/2511.21631)；[InternVL3.5](https://arxiv.org/abs/2508.18265)
- [2.5 新兴研究方向](/vlm-knowledge-interview.html#sec2-5)：[Qwen2.5-VL](https://arxiv.org/abs/2502.13923)
- [三、面试高频问答](/vlm-knowledge-interview.html#sec3)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Q1: CLIP 和 SigLIP 的核心区别？](/vlm-knowledge-interview.html#q1)：[CLIP](https://arxiv.org/abs/2103.00020)；[SigLIP](https://arxiv.org/abs/2303.15343)
- [Q2: LLaVA 训练流水线详解](/vlm-knowledge-interview.html#q2)：[LLaVA](https://arxiv.org/abs/2304.08485)；[LLaVA-1.5](https://arxiv.org/abs/2310.03744)；[LLaVA-OneVision](https://arxiv.org/abs/2408.03326)；[CLIP](https://arxiv.org/abs/2103.00020)；[SigLIP](https://arxiv.org/abs/2303.15343)；[ViT](https://arxiv.org/abs/2010.11929)
- [Q3: Visual Connector 的作用？为什么 MLP 就够了？](/vlm-knowledge-interview.html#q3)：[LLaVA-1.5](https://arxiv.org/abs/2310.03744)；[BLIP-2](https://arxiv.org/abs/2301.12597)；[Honeybee](https://arxiv.org/abs/2312.06742)；[ViT](https://arxiv.org/abs/2010.11929)
- [Q4: VLM 如何处理高分辨率图像？](/vlm-knowledge-interview.html#q4)：[Qwen2-VL](https://arxiv.org/abs/2409.12191)；[Qwen2.5-VL](https://arxiv.org/abs/2502.13923)；[RoPE](https://arxiv.org/abs/2104.09864)；[ViT](https://arxiv.org/abs/2010.11929)
- [Q5: Visual Grounding 如何实现？](/vlm-knowledge-interview.html#q5)：[Visual Genome](https://arxiv.org/abs/1602.07332)
- [Q6: MoE 如何应用于 VLM？](/vlm-knowledge-interview.html#q6)：[Qwen3-VL](https://arxiv.org/abs/2511.21631)；[DeepSeek-VL2](https://arxiv.org/abs/2412.10302)
- [Q7: 视频理解的核心挑战？](/vlm-knowledge-interview.html#q7)：[Qwen2.5-VL](https://arxiv.org/abs/2502.13923)；[Video-MME](https://arxiv.org/abs/2405.21075)；[ViT](https://arxiv.org/abs/2010.11929)
- [Q8: VLM 的 RLHF/DPO 与纯文本有何不同？](/vlm-knowledge-interview.html#q8)：[OPA-DPO](https://arxiv.org/abs/2501.09695)；[DPO](https://arxiv.org/abs/2305.18290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)
- [Q9: 如何减少 VLM 幻觉？](/vlm-knowledge-interview.html#q9)：[VCD](https://arxiv.org/abs/2311.16922)；[OPERA](https://arxiv.org/abs/2311.17911)；[DoLa](https://arxiv.org/abs/2309.03883)；[DPO](https://arxiv.org/abs/2305.18290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)
- [Q10: 设计多模态 RAG 系统](/vlm-knowledge-interview.html#q10)：[ColPali](https://arxiv.org/abs/2407.01449)；[RAG](https://arxiv.org/abs/2005.11401)
- [Q11: 如何高效部署 VLM？](/vlm-knowledge-interview.html#q11)：[FastV](https://arxiv.org/abs/2403.06764)；[AWQ](https://arxiv.org/abs/2306.00978)；[GPTQ](https://arxiv.org/abs/2210.17323)；[PagedAttention](https://arxiv.org/abs/2309.06180)；[FlashAttention](https://arxiv.org/abs/2205.14135)；[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[TensorRT-LLM](https://nvidia.github.io/TensorRT-LLM/)
- [四、代码实现题](/vlm-knowledge-interview.html#sec4)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [4.1 实现 Visual Projector](/vlm-knowledge-interview.html#code1)：[LLaVA-1.5](https://arxiv.org/abs/2310.03744)
- [4.2 交错图文输入的 Attention Mask](/vlm-knowledge-interview.html#code2)：[Transformer](https://arxiv.org/abs/1706.03762)；[LLaVA-OneVision](https://arxiv.org/abs/2408.03326)
- [4.3 图像 Tiling（高分辨率输入）](/vlm-knowledge-interview.html#code3)：[Qwen2.5-VL](https://arxiv.org/abs/2502.13923)；[LLaVA-OneVision](https://arxiv.org/abs/2408.03326)
- [五、必知论文清单](/vlm-knowledge-interview.html#sec5)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [六、面试准备要点总结](/vlm-knowledge-interview.html#sec6)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 强化学习面试速查手册（历史版本）

源文件：`content/archive/rl-interview-guide/index.html`

- [1. 符号系统完全手册](/legacy/rl-interview-guide.html#symbols)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [第一层：环境与交互基础](/legacy/rl-interview-guide.html#symbols)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [第二层：回报（Return）](/legacy/rl-interview-guide.html#symbols)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [第三层：价值函数](/legacy/rl-interview-guide.html#symbols)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [第四层：策略相关](/legacy/rl-interview-guide.html#symbols)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [第五层：PPO 专用](/legacy/rl-interview-guide.html#symbols)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [第六层：RLHF / DPO 专用](/legacy/rl-interview-guide.html#symbols)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [第七层：GRPO 专用](/legacy/rl-interview-guide.html#symbols)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [符号混淆速查](/legacy/rl-interview-guide.html#symbols)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [2. 核心概念与公式](/legacy/rl-interview-guide.html#core-concepts)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [MDP 五元组](/legacy/rl-interview-guide.html#core-concepts)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Bellman 方程](/legacy/rl-interview-guide.html#core-concepts)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [3. 策略梯度（Policy Gradient）到 PPO 演进](/legacy/rl-interview-guide.html#pg-to-ppo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [演进路线图](/legacy/rl-interview-guide.html#pg-to-ppo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Step 1: REINFORCE（Williams, 1992 — 蒙特卡洛策略梯度）](/legacy/rl-interview-guide.html#pg-to-ppo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Step 2: 引入 Baseline → Advantage](/legacy/rl-interview-guide.html#pg-to-ppo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Step 3: Actor-Critic（演员-评论家方法）](/legacy/rl-interview-guide.html#pg-to-ppo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Step 4: TRPO（Trust Region Policy Optimization，信任域策略优化）](/legacy/rl-interview-guide.html#pg-to-ppo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Step 5: PPO（Proximal Policy Optimization，近端策略优化）— 用 Clip 替代 KL](/legacy/rl-interview-guide.html#pg-to-ppo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [4. PPO（Proximal Policy Optimization）完全详解](/legacy/rl-interview-guide.html#ppo-detail)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Clip 机制逐情况分析](/legacy/rl-interview-guide.html#ppo-detail)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [GAE：Advantage 的实用计算方法](/legacy/rl-interview-guide.html#ppo-detail)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [PPO 完整训练循环](/legacy/rl-interview-guide.html#ppo-detail)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [PPO 总目标函数](/legacy/rl-interview-guide.html#ppo-detail)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [PPO 在 RLHF 中的应用](/legacy/rl-interview-guide.html#ppo-detail)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [5. GRPO（Group Relative Policy Optimization，组相对策略优化）详解](/legacy/rl-interview-guide.html#grpo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [动机：PPO 在 LLM 中的痛点](/legacy/rl-interview-guide.html#grpo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [GRPO 核心做法](/legacy/rl-interview-guide.html#grpo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [GRPO vs PPO 对比](/legacy/rl-interview-guide.html#grpo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [DeepSeek-R1 中的实践](/legacy/rl-interview-guide.html#grpo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [6. RLHF（Reinforcement Learning from Human Feedback，人类反馈强化学习）完整流程](/legacy/rl-interview-guide.html#rlhf)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [7. RLVR（Reinforcement Learning with Verifiable Rewards，可验证奖励强化学习）范式详解](/legacy/rl-interview-guide.html#rlvr)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [什么是 RLVR？](/legacy/rl-interview-guide.html#rlvr)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [RLVR 在整体知识体系中的位置](/legacy/rl-interview-guide.html#rlvr)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [为什么 RLVR 突然火了？](/legacy/rl-interview-guide.html#rlvr)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [RLVR 的标志性发现（DeepSeek-R1）](/legacy/rl-interview-guide.html#rlvr)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [RLVR 的 Reward 设计](/legacy/rl-interview-guide.html#rlvr)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [RLVR 的适用边界](/legacy/rl-interview-guide.html#rlvr)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [RLVR vs RLHF 完整对比](/legacy/rl-interview-guide.html#rlvr)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [RLVR 的进阶话题](/legacy/rl-interview-guide.html#rlvr)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [面试中怎么讲 RLVR](/legacy/rl-interview-guide.html#rlvr)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [8. DPO（Direct Preference Optimization，直接偏好优化）公式推导](/legacy/rl-interview-guide.html#dpo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [核心洞察](/legacy/rl-interview-guide.html#dpo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [推导过程](/legacy/rl-interview-guide.html#dpo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [为什么一个损失同时完成"打分+优化"？](/legacy/rl-interview-guide.html#dpo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [梯度的直觉](/legacy/rl-interview-guide.html#dpo)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [9. Reward 设计方法论](/legacy/rl-interview-guide.html#reward)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Reward 来源的完整谱系](/legacy/rl-interview-guide.html#reward)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [Reward Shaping 的风险与理论](/legacy/rl-interview-guide.html#reward)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [10. 算法对比总结](/legacy/rl-interview-guide.html#comparison)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [策略优化算法对比](/legacy/rl-interview-guide.html#comparison)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [对齐算法对比](/legacy/rl-interview-guide.html#comparison)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [如何选择？](/legacy/rl-interview-guide.html#comparison)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [算法数据使用方式对比](/legacy/rl-interview-guide.html#comparison)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [演进哲学](/legacy/rl-interview-guide.html#comparison)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [11. 高频面试问答](/legacy/rl-interview-guide.html#faq)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 11 · DDPM：从变分推断到噪声预测

源文件：`content/series/dlm-survey/s00a_ddpm.html`

- [机制与验收：加权界与简化目标](/dlm-survey/s00a_ddpm.html#mechanism-review)：[VAE](https://arxiv.org/abs/1312.6114)；[DDPM §2–3](https://arxiv.org/abs/2006.11239)
- [第一步：概率模型定义](/dlm-survey/s00a_ddpm.html#step1)：[DDPM](https://arxiv.org/abs/2006.11239)；[Score-SDE](https://arxiv.org/abs/2011.13456)；[VAE](https://arxiv.org/abs/1312.6114)
- [第二步：优化目标与证据下界 (ELBO)](/dlm-survey/s00a_ddpm.html#step2)：[DDPM](https://arxiv.org/abs/2006.11239)；[VAE](https://arxiv.org/abs/1312.6114)
- [第三步：$L_{VLB}$ 的数学拆解](/dlm-survey/s00a_ddpm.html#step3)：[DDPM](https://arxiv.org/abs/2006.11239)
- [第四步：真实后验分布 $q(\mathbf{x}_{t-1} | \mathbf{x}_t, \mathbf{x}_0)$ 的解析推导](/dlm-survey/s00a_ddpm.html#step4)：[DDPM](https://arxiv.org/abs/2006.11239)
- [第五步：损失函数的等价化简](/dlm-survey/s00a_ddpm.html#step5)：[DDPM](https://arxiv.org/abs/2006.11239)
- [附录：算法伪代码](/dlm-survey/s00a_ddpm.html#appendix)：[DDPM](https://arxiv.org/abs/2006.11239)；[DDIM](https://arxiv.org/abs/2010.02502)；[Score-SDE](https://arxiv.org/abs/2011.13456)

### 12 · 连续时间生成模型：ODE、SDE 与 Flow Matching

源文件：`content/series/dlm-survey/s00b_flow_sde.html`

- [机制与验收：路径、时间与求解器](/dlm-survey/s00b_flow_sde.html#mechanism-review)：[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)；[DPM-Solver](https://arxiv.org/abs/2206.00927v3)
- [时间约定声明](/dlm-survey/s00b_flow_sde.html#citation-sources-2)：[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)；[DDPM](https://arxiv.org/abs/2006.11239)
- [1. 直觉：从噪声到数据的连续演化](/dlm-survey/s00b_flow_sde.html#sec1)：[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)
- [2. 连续时间演化方程](/dlm-survey/s00b_flow_sde.html#sec2)：[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)
- [2.1 确定性演化：ODE 与连续性方程](/dlm-survey/s00b_flow_sde.html#citation-sources-5)：[Flow Matching](https://arxiv.org/abs/2210.02747)；[Score-SDE](https://arxiv.org/abs/2011.13456)
- [2.2 随机演化：SDE 与 Fokker–Planck 方程](/dlm-survey/s00b_flow_sde.html#citation-sources-6)：[Score-SDE](https://arxiv.org/abs/2011.13456)
- [2.3 两种演化的关键关系](/dlm-survey/s00b_flow_sde.html#citation-sources-7)：[Score-SDE](https://arxiv.org/abs/2011.13456)
- [3. 理想路径的构建](/dlm-survey/s00b_flow_sde.html#sec3)：[Flow Matching](https://arxiv.org/abs/2210.02747)
- [3.1 条件路径 $p_t(x|z)$](/dlm-survey/s00b_flow_sde.html#citation-sources-9)：[Flow Matching](https://arxiv.org/abs/2210.02747)；[Rectified Flow](https://arxiv.org/abs/2209.03003)；[VAE](https://arxiv.org/abs/1312.6114)
- [3.2 边际路径 $p_t(x)$](/dlm-survey/s00b_flow_sde.html#citation-sources-10)：[Flow Matching](https://arxiv.org/abs/2210.02747)
- [4. 向量场的构建：描述路径的动力学](/dlm-survey/s00b_flow_sde.html#sec4)：[Flow Matching](https://arxiv.org/abs/2210.02747)
- [4.1 条件向量场 $u_t(x|z)$](/dlm-survey/s00b_flow_sde.html#citation-sources-12)：[Flow Matching](https://arxiv.org/abs/2210.02747)
- [4.2 边际向量场 $u_t(x)$ —— 真正的训练目标](/dlm-survey/s00b_flow_sde.html#citation-sources-13)：[Flow Matching](https://arxiv.org/abs/2210.02747)
- [4.3 Score Function 与噪声预测](/dlm-survey/s00b_flow_sde.html#citation-sources-14)：[Score-SDE](https://arxiv.org/abs/2011.13456)；[DDPM](https://arxiv.org/abs/2006.11239)
- [5. ODE、SDE 与概率流 ODE 的统一](/dlm-survey/s00b_flow_sde.html#sec5)：[Score-SDE](https://arxiv.org/abs/2011.13456)
- [5.1 核心统一公式](/dlm-survey/s00b_flow_sde.html#citation-sources-16)：[Score-SDE](https://arxiv.org/abs/2011.13456)
- [5.2 概率流 ODE（Probability Flow ODE）](/dlm-survey/s00b_flow_sde.html#citation-sources-17)：[Score-SDE](https://arxiv.org/abs/2011.13456)；[DDIM](https://arxiv.org/abs/2010.02502)
- [5.3 最优传输与直线路径（Optimal Transport & Rectified Flow）](/dlm-survey/s00b_flow_sde.html#citation-sources-18)：[Rectified Flow](https://arxiv.org/abs/2209.03003)；[DDPM](https://arxiv.org/abs/2006.11239)；[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)
- [5.4 DDPM 与 Score-based 模型的统一：从变分推断到 SDE](/dlm-survey/s00b_flow_sde.html#citation-sources-19)：[DDPM](https://arxiv.org/abs/2006.11239)；[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)
- [6. 训练目标](/dlm-survey/s00b_flow_sde.html#sec6)：[Flow Matching](https://arxiv.org/abs/2210.02747)；[Score-SDE](https://arxiv.org/abs/2011.13456)
- [6.1 Flow Matching 损失](/dlm-survey/s00b_flow_sde.html#citation-sources-21)：[Flow Matching](https://arxiv.org/abs/2210.02747)
- [6.2 Score Matching 损失](/dlm-survey/s00b_flow_sde.html#citation-sources-22)：[Score-SDE](https://arxiv.org/abs/2011.13456)
- [6.3 核心定理：条件损失与边际损失梯度等价](/dlm-survey/s00b_flow_sde.html#citation-sources-23)：[Flow Matching](https://arxiv.org/abs/2210.02747)
- [6.4 DDPM 损失函数的推导](/dlm-survey/s00b_flow_sde.html#citation-sources-24)：[DDPM](https://arxiv.org/abs/2006.11239)；[Score-SDE](https://arxiv.org/abs/2011.13456)；[VAE](https://arxiv.org/abs/1312.6114)
- [7. 推理与采样算法](/dlm-survey/s00b_flow_sde.html#sec7)：[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)
- [7.1 Flow Matching：ODE 采样](/dlm-survey/s00b_flow_sde.html#citation-sources-26)：[Flow Matching](https://arxiv.org/abs/2210.02747)
- [7.2 Score-based Diffusion：SDE 采样](/dlm-survey/s00b_flow_sde.html#citation-sources-27)：[Score-SDE](https://arxiv.org/abs/2011.13456)
- [7.3 DDPM 采样（离散时间）](/dlm-survey/s00b_flow_sde.html#citation-sources-28)：[DDPM](https://arxiv.org/abs/2006.11239)
- [7.4 一步或少步采样](/dlm-survey/s00b_flow_sde.html#citation-sources-29)：[Consistency Models](https://arxiv.org/abs/2303.01469)；[DDPM](https://arxiv.org/abs/2006.11239)；[DDIM](https://arxiv.org/abs/2010.02502)；[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)
- [附录](/dlm-survey/s00b_flow_sde.html#appendix)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [附录 A：连续性方程推导](/dlm-survey/s00b_flow_sde.html)：[Flow Matching for Generative Modeling](https://arxiv.org/abs/2210.02747)
- [附录 B：重参数化技巧（Reparameterization Trick）](/dlm-survey/s00b_flow_sde.html#citation-sources-32)：[VAE](https://arxiv.org/abs/1312.6114)
- [附录 C：标准布朗运动（Wiener Process）](/dlm-survey/s00b_flow_sde.html#citation-sources-33)：[Score-SDE](https://arxiv.org/abs/2011.13456)
- [附录 D：Fokker–Planck 方程推导（验证 SDE 与连续性方程的相容性）](/dlm-survey/s00b_flow_sde.html#citation-sources-34)：[Score-SDE](https://arxiv.org/abs/2011.13456)
- [附录 E：Fokker–Planck 方程的标准推导](/dlm-survey/s00b_flow_sde.html#citation-sources-35)：[Score-SDE](https://arxiv.org/abs/2011.13456)
- [附录 F：条件/边际损失梯度等价证明](/dlm-survey/s00b_flow_sde.html#citation-sources-36)：[Flow Matching](https://arxiv.org/abs/2210.02747)；[Score-SDE](https://arxiv.org/abs/2011.13456)

### 01 · 扩散语言模型概述与主要路线

源文件：`content/series/dlm-survey/s01_overview.html`

- [01  扩散语言模型概述与主要路线](/dlm-survey/s01_overview.html#s1)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [机制与验收：分类轴不能混成排名](/dlm-survey/s01_overview.html#mechanism-review)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [1.1 为什么需要扩散语言模型？](/dlm-survey/s01_overview.html#citation-sources-3)：[VAE](https://arxiv.org/abs/1312.6114)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)
- [1.2 四类主要路线概览](/dlm-survey/s01_overview.html#reading-section-4)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [1.3 四类路线的关系与演化](/dlm-survey/s01_overview.html#reading-section-5)：[DDPM](https://arxiv.org/abs/2006.11239)；[Flow Matching](https://arxiv.org/abs/2210.02747)；[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[Diffusion-LM](https://arxiv.org/abs/2205.14217)；[VAE](https://arxiv.org/abs/1312.6114)
- [1.4 阅读路线建议](/dlm-survey/s01_overview.html)：无就近出处链接；需结合父节/目录/自拟示例判断。

### 03 · 离散空间扩散 (Discrete Diffusion)

源文件：`content/series/dlm-survey/s02_discrete.html`

- [02  离散空间扩散 (Discrete Diffusion)](/dlm-survey/s02_discrete.html#s2)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [机制与验收：噪声核决定什么](/dlm-survey/s02_discrete.html#mechanism-review)：[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)
- [2.1 D3PM：离散扩散的开山鼻祖](/dlm-survey/s02_discrete.html#citation-sources-3)：[DDPM](https://arxiv.org/abs/2006.11239)；[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[VAE](https://arxiv.org/abs/1312.6114)；[2107.03006](https://arxiv.org/abs/2107.03006)
- [2.2 MDLM：Mask 机制与扩散的完美结合](/dlm-survey/s02_discrete.html#citation-sources-4)：[DDPM](https://arxiv.org/abs/2006.11239)；[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[VAE](https://arxiv.org/abs/1312.6114)；[2406.07524](https://arxiv.org/abs/2406.07524)
- [2.3 LLaDA：扩散模型走向大模型时代](/dlm-survey/s02_discrete.html#citation-sources-5)：[RMSNorm](https://arxiv.org/abs/1910.07467)；[RoPE](https://arxiv.org/abs/2104.09864)；[SwiGLU](https://arxiv.org/abs/2002.05202)；[GQA](https://arxiv.org/abs/2305.13245)；[DDPM](https://arxiv.org/abs/2006.11239)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[VAE](https://arxiv.org/abs/1312.6114)；[MMLU](https://arxiv.org/abs/2009.03300)；[GSM8K](https://arxiv.org/abs/2110.14168)；[HellaSwag](https://arxiv.org/abs/1905.07830)；[HumanEval](https://arxiv.org/abs/2107.03374)；[2502.09992](https://arxiv.org/abs/2502.09992)
- [2.4 LLaDA 2.0 (MoE)：100B 规模的稀疏激活](/dlm-survey/s02_discrete.html#citation-sources-6)：[LLaDA](https://arxiv.org/abs/2502.09992)；[HumanEval](https://arxiv.org/abs/2107.03374)；[LLaDA2.0: Scaling Up Diffusion Language Models to 100B](https://arxiv.org/abs/2512.15745)；[LLaDA-MoE: A Sparse MoE Diffusion Language Model](https://arxiv.org/abs/2509.24389)；[2512.15745](https://arxiv.org/abs/2512.15745)；[2509.24389](https://arxiv.org/abs/2509.24389)
- [2.5 Dream 7B：表征对齐的扩散模型](/dlm-survey/s02_discrete.html#citation-sources-7)：[DDPM](https://arxiv.org/abs/2006.11239)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[Dream 7B: Diffusion Large Language Models](https://arxiv.org/abs/2508.15487)；[2508.15487](https://arxiv.org/abs/2508.15487)
- [2.6 Seed Diffusion：字节跳动的大规模扩散 LM](/dlm-survey/s02_discrete.html#citation-sources-8)：[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[Seed Diffusion: A Large-Scale Diffusion Language Model with High-Speed Inference](https://arxiv.org/abs/2508.02193)；[2508.02193](https://arxiv.org/abs/2508.02193)
- [2.7 SEDD：第四范式——比率估计](/dlm-survey/s02_discrete.html#citation-sources-9)：[SEDD](https://arxiv.org/abs/2310.16834)；[2310.16834](https://arxiv.org/abs/2310.16834)
- [2.8 DiffuLLaMA / DiffuGPT：AR 适配为扩散](/dlm-survey/s02_discrete.html#citation-sources-10)：[GSM8K](https://arxiv.org/abs/2110.14168)；[HumanEval](https://arxiv.org/abs/2107.03374)；[Scaling Diffusion Language Models via Adaptation from Autoregressive Models](https://arxiv.org/abs/2410.17891)；[2410.17891](https://arxiv.org/abs/2410.17891)
- [2.9 离散扩散演进总结](/dlm-survey/s02_discrete.html#citation-sources-11)：[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[VAE](https://arxiv.org/abs/1312.6114)
- [2.10 Diffusion Duality：Uniform ELBO 为什么比 Gaussian 更 tight？ ⭐](/dlm-survey/s02_discrete.html#citation-sources-12)：[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[FS-DFM](https://arxiv.org/abs/2509.20624v5)；[Looped Transformer theory](https://arxiv.org/abs/2410.01405)；[VAE](https://arxiv.org/abs/1312.6114)；[The Diffusion Duality](https://arxiv.org/abs/2506.10892)；[2506.10892](https://arxiv.org/abs/2506.10892)

### 04 · 块扩散与半自回归 (Block / Semi-AR)

源文件：`content/series/dlm-survey/s03_block.html`

- [03  块扩散与半自回归 (Block / Semi-AR)](/dlm-survey/s03_block.html#s3)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [机制与验收：因子化不等于精确块似然](/dlm-survey/s03_block.html#mechanism-review)：[VAE](https://arxiv.org/abs/1312.6114)
- [3.1 BD3LM：AR 与 Diffusion 的精确插值 ⭐](/dlm-survey/s03_block.html#citation-sources-3)：[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[VAE](https://arxiv.org/abs/1312.6114)；[Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models](https://arxiv.org/abs/2503.09573)；[2503.09573](https://arxiv.org/abs/2503.09573)
- [3.2 SDAR：AR 预训练 → 块扩散适配](/dlm-survey/s03_block.html#citation-sources-4)：[MMLU](https://arxiv.org/abs/2009.03300)；[HumanEval](https://arxiv.org/abs/2107.03374)；[GPQA](https://arxiv.org/abs/2311.12022)；[SDAR: A Synergistic Diffusion-AutoRegression Paradigm for Scalable Sequence Generation](https://arxiv.org/abs/2510.06303)；[2510.06303](https://arxiv.org/abs/2510.06303)
- [3.3 SSD-LM：半自回归扩散的先驱](/dlm-survey/s03_block.html#citation-sources-5)：[SSD-LM: Semi-autoregressive Simplex-based Diffusion Language Model for Text Generation and Modular Control](https://arxiv.org/abs/2210.17432)；[2210.17432](https://arxiv.org/abs/2210.17432)
- [3.4 Blockwise SFT 与 BlockGen：训练与采样优化](/dlm-survey/s03_block.html#citation-sources-6)：[Blockwise SFT for Diffusion Language Models: Reconciling Bidirectional Attention and Autoregressive Decoding](https://arxiv.org/abs/2508.19529)；[BlockGen: Flexible Blockwise Sequence Modeling with Hybrid Samplers](https://arxiv.org/abs/2606.02241)；[2508.19529](https://arxiv.org/abs/2508.19529)；[2606.02241](https://arxiv.org/abs/2606.02241)
- [3.5 DFlash：扩散投机解码的里程碑 ⭐](/dlm-survey/s03_block.html#citation-sources-7)：[Transformer](https://arxiv.org/abs/1706.03762)；[DFlash: Block Diffusion for Flash Speculative Decoding](https://arxiv.org/abs/2602.06036)；[2602.06036](https://arxiv.org/abs/2602.06036)；[github.com/z-lab/dflash](https://github.com/z-lab/dflash)
- [3.6 NVIDIA Nemotron-Diffusion：三模态统一 ⭐](/dlm-survey/s03_block.html#citation-sources-8)：[LoRA](https://arxiv.org/abs/2106.09685)
- [3.7 TiDAR：扩散思考 + 自回归说话](/dlm-survey/s03_block.html#citation-sources-9)：[TiDAR: Think in Diffusion, Talk in Autoregression](https://arxiv.org/abs/2511.08923)；[2511.08923](https://arxiv.org/abs/2511.08923)
- [3.8 DiffuSpec / DART / PARD：投机解码家族](/dlm-survey/s03_block.html#citation-sources-10)：[DiffuSpec: Unlocking Diffusion Language Models for Speculative Decoding](https://arxiv.org/abs/2510.02358)；[DART: Diffusion-Inspired Speculative Decoding for Fast LLM Inference](https://arxiv.org/abs/2601.19278)；[PARD: Accelerating LLM Inference with Low-Cost PARallel Draft Model Adaptation](https://arxiv.org/abs/2504.18583)；[2510.02358](https://arxiv.org/abs/2510.02358)；[2601.19278](https://arxiv.org/abs/2601.19278)；[2504.18583](https://arxiv.org/abs/2504.18583)
- [3.9 Fast-dLLM 系列 (NVIDIA)](/dlm-survey/s03_block.html#citation-sources-11)：[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[FS-DFM](https://arxiv.org/abs/2509.20624v5)；[Fast-dLLM: Training-free Acceleration of Diffusion LLM by Enabling KV Cache and Parallel Decoding](https://arxiv.org/abs/2505.22618)；[Fast-dLLM v2: Efficient Block-Diffusion LLM](https://arxiv.org/abs/2509.26328)；[2505.22618](https://arxiv.org/abs/2505.22618)；[2509.26328](https://arxiv.org/abs/2509.26328)

### 05 · 连续隐空间扩散 (Continuous DLLM)

源文件：`content/series/dlm-survey/s04_continuous.html`

- [04  连续隐空间扩散 (Continuous DLLM)](/dlm-survey/s04_continuous.html#s4)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [机制与验收：先拆重建与生成误差](/dlm-survey/s04_continuous.html#mechanism-review)：[Diffusion-LM](https://arxiv.org/abs/2205.14217)；[VAE](https://arxiv.org/abs/1312.6114)
- [4.0 Diffusion-LM：连续文本扩散的奠基之作](/dlm-survey/s04_continuous.html#citation-sources-3)：[DDPM](https://arxiv.org/abs/2006.11239)；[Diffusion-LM](https://arxiv.org/abs/2205.14217)；[2205.14217](https://arxiv.org/abs/2205.14217)
- [4.1 COLA：字节跳动的连续隐空间扩散](/dlm-survey/s04_continuous.html#citation-sources-4)：[Flow Matching](https://arxiv.org/abs/2210.02747)；[VAE](https://arxiv.org/abs/1312.6114)；[MMLU](https://arxiv.org/abs/2009.03300)；[Continuous Latent Diffusion Language Model](https://arxiv.org/abs/2605.06548)；[2605.06548](https://arxiv.org/abs/2605.06548)
- [4.2 Apple CADD：连续增强离散扩散](/dlm-survey/s04_continuous.html#citation-sources-5)：[Speculative Sampling](https://arxiv.org/abs/2302.01318)；[Speculative Decoding](https://arxiv.org/abs/2211.17192)；[Continuously Augmented Discrete Diffusion model for Categorical Generative Modeling](https://arxiv.org/abs/2510.01329)；[2510.01329](https://arxiv.org/abs/2510.01329)
- [4.3 何恺明团队：从 Diffusion Loss 到 ELF ⭐](/dlm-survey/s04_continuous.html#citation-sources-6)：[Flow Matching](https://arxiv.org/abs/2210.02747)；[ELF: Embedded Language Flows](https://arxiv.org/abs/2605.10938)；[Autoregressive Image Generation without Vector Quantization](https://arxiv.org/abs/2406.11838)；[Back to Basics: Let Denoising Generative Models Denoise](https://arxiv.org/abs/2511.13720)；[2605.10938](https://arxiv.org/abs/2605.10938)；[2406.11838](https://arxiv.org/abs/2406.11838)；[2511.13720](https://arxiv.org/abs/2511.13720)
- [4.4 CCDD：连续-离散联合扩散](/dlm-survey/s04_continuous.html#citation-sources-7)：[Coevolutionary Continuous Discrete Diffusion: Make Your Diffusion Language Model a Latent Reasoner](https://arxiv.org/abs/2510.03206)；[2510.03206](https://arxiv.org/abs/2510.03206)
- [4.5 LangFlow：连续扩散首次匹敌离散](/dlm-survey/s04_continuous.html#citation-sources-8)：[Transformer](https://arxiv.org/abs/1706.03762)；[Flow Matching](https://arxiv.org/abs/2210.02747)；[Looped Transformer theory](https://arxiv.org/abs/2410.01405)；[LangFlow: Continuous Diffusion Rivals Discrete in Language Modeling](https://arxiv.org/abs/2604.11748)；[2604.11748](https://arxiv.org/abs/2604.11748)
- [4.6 TextLDM：视觉 DiT 配方迁移语言](/dlm-survey/s04_continuous.html#citation-sources-9)：[Rectified Flow](https://arxiv.org/abs/2209.03003)；[VAE](https://arxiv.org/abs/1312.6114)；[TextLDM: Language Modeling with Continuous Latent Diffusion](https://arxiv.org/abs/2605.07748)；[2605.07748](https://arxiv.org/abs/2605.07748)
- [4.7 Plaid：连续 DLM 的首个 Scaling Law ⭐](/dlm-survey/s04_continuous.html#citation-sources-10)：[Flow Matching](https://arxiv.org/abs/2210.02747)；[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[Diffusion-LM](https://arxiv.org/abs/2205.14217)；[FS-DFM](https://arxiv.org/abs/2509.20624v5)；[Scaling Laws](https://arxiv.org/abs/2001.08361)；[VAE](https://arxiv.org/abs/1312.6114)；[Continuous Diffusion Scales Competitively with Discrete Diffusion for Language](https://arxiv.org/abs/2605.18530)；[2605.18530](https://arxiv.org/abs/2605.18530)

### 02 · 扩散模型的预测目标与参数化比较

源文件：`content/series/dlm-survey/s05_paradigms.html`

- [05  扩散模型的预测目标与参数化比较](/dlm-survey/s05_paradigms.html#s5)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [机制与验收：可转换参数化与损失权重](/dlm-survey/s05_paradigms.html#mechanism-review)：[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)
- [5.1 连续扩散的三大预测目标](/dlm-survey/s05_paradigms.html#citation-sources-3)：[DDPM](https://arxiv.org/abs/2006.11239)；[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[VAE](https://arxiv.org/abs/1312.6114)
- [5.2 离散扩散的预测范式](/dlm-survey/s05_paradigms.html#citation-sources-4)：[DDPM](https://arxiv.org/abs/2006.11239)；[SEDD](https://arxiv.org/abs/2310.16834)；[2310.16834](https://arxiv.org/abs/2310.16834)
- [5.3 Discrete Flow Matching：Flow Matching 推广到离散空间 ⭐](/dlm-survey/s05_paradigms.html#citation-sources-5)：[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)；[Discrete Flow Matching](https://arxiv.org/abs/2407.15595v2)；[FS-DFM](https://arxiv.org/abs/2509.20624v5)；[Discrete Flow Matching（2407.15595v2）](https://arxiv.org/abs/2407.15595v2)；[Few-Step Diffusion Language Models（2509.20624v5，ICLR 2026）](https://arxiv.org/abs/2509.20624v5)
- [5.4 六大范式统一对比](/dlm-survey/s05_paradigms.html#citation-sources-6)：[DDPM](https://arxiv.org/abs/2006.11239)；[Score-SDE](https://arxiv.org/abs/2011.13456)；[Flow Matching](https://arxiv.org/abs/2210.02747)；[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[Diffusion-LM](https://arxiv.org/abs/2205.14217)；[FS-DFM](https://arxiv.org/abs/2509.20624v5)

### 06 · DLM Scaling Laws 与 AR 对比

源文件：`content/series/dlm-survey/s06_scaling.html`

- [06  DLM Scaling Laws 与 AR 对比](/dlm-survey/s06_scaling.html#s6)：[Scaling Laws](https://arxiv.org/abs/2001.08361)
- [机制与验收：有效数据与相同计算](/dlm-survey/s06_scaling.html#mechanism-review)：[VAE](https://arxiv.org/abs/1312.6114)
- [6.1 核心发现：DLM vs AR Scaling](/dlm-survey/s06_scaling.html#citation-sources-3)：[Chinchilla](https://arxiv.org/abs/2203.15556)；[Scaling Diffusion Language Models via Adaptation from Autoregressive Models](https://arxiv.org/abs/2410.17891)；[Diffusion Beats Autoregressive in Data-Constrained Settings](https://arxiv.org/abs/2507.15857)；[2410.17891](https://arxiv.org/abs/2410.17891)；[2507.15857](https://arxiv.org/abs/2507.15857)
- [6.2 DLM 过拟合的"反直觉"优势 ⭐](/dlm-survey/s06_scaling.html#citation-sources-4)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [6.3 DLM 解码的"取巧"行为](/dlm-survey/s06_scaling.html#citation-sources-5)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [6.4 DLM 的超级数据学习能力 ⭐](/dlm-survey/s06_scaling.html#citation-sources-6)：[LLaDA](https://arxiv.org/abs/2502.09992)；[Chinchilla](https://arxiv.org/abs/2203.15556)；[Scaling Laws](https://arxiv.org/abs/2001.08361)；[MMLU](https://arxiv.org/abs/2009.03300)；[HellaSwag](https://arxiv.org/abs/1905.07830)；[Diffusion Language Models are Super Data Learners](https://arxiv.org/abs/2511.03276)；[What Makes Diffusion Language Models Super Data Learners?](https://arxiv.org/abs/2510.04071)；[Training Optimal Large Diffusion Language Models](https://arxiv.org/abs/2510.03280)；[Demasking Fine-Tuning for Knowledge Injection in Autoregressive and Diffusion LLMs](https://arxiv.org/abs/2510.09885)；[2511.03276](https://arxiv.org/abs/2511.03276)；[2510.04071](https://arxiv.org/abs/2510.04071)；[2510.03280](https://arxiv.org/abs/2510.03280)；[2510.09885](https://arxiv.org/abs/2510.09885)
- [6.5 Scaling Laws 的噪声类型依赖性 ⭐](/dlm-survey/s06_scaling.html#citation-sources-7)：[Chinchilla](https://arxiv.org/abs/2203.15556)；[Scaling Laws](https://arxiv.org/abs/2001.08361)；[Scaling Behavior of Discrete Diffusion Language Models](https://arxiv.org/abs/2512.10858)；[2512.10858](https://arxiv.org/abs/2512.10858)
- [6.6 "Masked Diffusion 不是终极范式"](/dlm-survey/s06_scaling.html#citation-sources-8)：[VAE](https://arxiv.org/abs/1312.6114)；[GSM8K](https://arxiv.org/abs/2110.14168)；[GPQA](https://arxiv.org/abs/2311.12022)；[Scaling Beyond Masked Diffusion Language Models](https://arxiv.org/abs/2602.15014)；[2602.15014](https://arxiv.org/abs/2602.15014)
- [6.7 Scaling Laws 总结表](/dlm-survey/s06_scaling.html#citation-sources-9)：[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[FS-DFM](https://arxiv.org/abs/2509.20624v5)；[Chinchilla](https://arxiv.org/abs/2203.15556)；[Scaling Laws](https://arxiv.org/abs/2001.08361)；[VAE](https://arxiv.org/abs/1312.6114)；[GSM8K](https://arxiv.org/abs/2110.14168)

### 07 · DLM 投机解码：DFlash 与 MTP 比较

源文件：`content/series/dlm-survey/s07_speculative.html`

- [07  DLM 投机解码：DFlash 与 MTP 比较](/dlm-survey/s07_speculative.html#s7)：[Multi-Token Prediction](https://arxiv.org/abs/2404.19737)
- [机制与验收：草稿、验证与精确性](/dlm-survey/s07_speculative.html#mechanism-review)：[Speculative Sampling](https://arxiv.org/abs/2302.01318)；[Speculative Decoding](https://arxiv.org/abs/2211.17192)；[Speculative Decoding](https://arxiv.org/abs/2211.17192v1)
- [7.0 投机解码基础概念](/dlm-survey/s07_speculative.html#citation-sources-3)：[Speculative Sampling](https://arxiv.org/abs/2302.01318)；[Speculative Decoding](https://arxiv.org/abs/2211.17192)
- [7.1 DFlash vs MTP 对比](/dlm-survey/s07_speculative.html#citation-sources-4)：[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[Multi-Token Prediction](https://arxiv.org/abs/2404.19737)
- [7.2 投机系统中 AR vs DLM 的发散性分析](/dlm-survey/s07_speculative.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [7.3 Block Diffusion 做投机的精度问题](/dlm-survey/s07_speculative.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [7.4 投机解码完整时间线](/dlm-survey/s07_speculative.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [7.5 dLLM 加速推理新进展 (2025-2026) ⭐](/dlm-survey/s07_speculative.html#citation-sources-8)：[RoPE](https://arxiv.org/abs/2104.09864)；[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[FS-DFM](https://arxiv.org/abs/2509.20624v5)

### 08 · ELBO 问题与 RL 训练 (SPG / GDSD)

源文件：`content/series/dlm-survey/s08_elbo_rl.html`

- [08  ELBO 问题与 RL 训练 (SPG / GDSD)](/dlm-survey/s08_elbo_rl.html#s8)：[VAE](https://arxiv.org/abs/1312.6114)
- [机制与验收：三个概率、两类误差](/dlm-survey/s08_elbo_rl.html#mechanism-review)：[VAE](https://arxiv.org/abs/1312.6114)；[SPG v1 §3/算法1](https://arxiv.org/html/2510.09541v1#S3)；[GDSD v1 §3式6–10](https://arxiv.org/html/2605.29398v1#S3)
- [8.1 ELBO 的根本问题](/dlm-survey/s08_elbo_rl.html#citation-sources-3)：[VAE](https://arxiv.org/abs/1312.6114)；[TUBE: Tangent Upper Bound on Evidence for Discrete Diffusion Language Models](https://arxiv.org/abs/2605.24292)；[2605.24292](https://arxiv.org/abs/2605.24292)
- [8.2 让 ELBO 更紧的尝试](/dlm-survey/s08_elbo_rl.html#citation-sources-4)：[VAE](https://arxiv.org/abs/1312.6114)；[DUEL: Exact Likelihood Reshapes Masked Diffusion Scaling Laws and Beyond](https://arxiv.org/abs/2603.01367)；[TUBE: Tangent Upper Bound on Evidence for Discrete Diffusion Language Models](https://arxiv.org/abs/2605.24292)；[2603.01367](https://arxiv.org/abs/2603.01367)；[2605.24292](https://arxiv.org/abs/2605.24292)
- [8.3 SPG：三明治策略梯度 ⭐](/dlm-survey/s08_elbo_rl.html#citation-sources-5)：[VAE](https://arxiv.org/abs/1312.6114)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[GSM8K](https://arxiv.org/abs/2110.14168)；[REINFORCE](https://doi.org/10.1007/BF00992696)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)；[SPG: Sandwiched Policy Gradient for Masked Diffusion Language Models](https://arxiv.org/abs/2510.09541)；[2510.09541](https://arxiv.org/abs/2510.09541)
- [8.4 GDSD：自蒸馏绕过 ELBO ⭐](/dlm-survey/s08_elbo_rl.html#citation-sources-6)：[LLaDA](https://arxiv.org/abs/2502.09992)；[VAE](https://arxiv.org/abs/1312.6114)；[GDSD: Reinforcement Learning as Guided Denoiser Self-Distillation for Diffusion Language Models](https://arxiv.org/abs/2605.29398)；[2605.29398](https://arxiv.org/abs/2605.29398)
- [8.5 d1：首个 dLLM 推理 RL 框架 ⭐](/dlm-survey/s08_elbo_rl.html#citation-sources-7)：[VAE](https://arxiv.org/abs/1312.6114)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[DeepSeek-R1](https://arxiv.org/abs/2501.12948)；[GSM8K](https://arxiv.org/abs/2110.14168)；[d1: Scaling Reasoning in Diffusion Large Language Models via Reinforcement Learning](https://arxiv.org/abs/2504.12216)；[2504.12216](https://arxiv.org/abs/2504.12216)
- [8.6 DiSPO：扩散状态策略优化](/dlm-survey/s08_elbo_rl.html#citation-sources-8)：[MDLM](https://arxiv.org/abs/2406.07524)；[VAE](https://arxiv.org/abs/1312.6114)；[DPO](https://arxiv.org/abs/2305.18290)；[Diffusion-State Policy Optimization for Masked Diffusion Language Models](https://arxiv.org/abs/2602.06462)；[2602.06462](https://arxiv.org/abs/2602.06462)
- [8.7 MDPO：解决训练-推理分布偏移](/dlm-survey/s08_elbo_rl.html#citation-sources-9)：[VAE](https://arxiv.org/abs/1312.6114)；[GSM8K](https://arxiv.org/abs/2110.14168)；[MDPO: Overcoming the Training-Inference Divide of Masked Diffusion Language Models](https://arxiv.org/abs/2508.13148)；[2508.13148](https://arxiv.org/abs/2508.13148)
- [8.8 DiFFPO：统一的 dLLM RL 框架](/dlm-survey/s08_elbo_rl.html#citation-sources-10)：[VAE](https://arxiv.org/abs/1312.6114)；[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)；[DiFFPO: Training Diffusion LLMs to Reason Fast and Furious via Reinforcement Learning](https://arxiv.org/abs/2510.02212)；[2510.02212](https://arxiv.org/abs/2510.02212)
- [8.9 DARE：统一 dLLM 后训练框架](/dlm-survey/s08_elbo_rl.html#citation-sources-11)：[DPO](https://arxiv.org/abs/2305.18290)；[PPO](https://arxiv.org/abs/1707.06347)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[GSM8K](https://arxiv.org/abs/2110.14168)；[Reward shaping](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf)；[DARE: Diffusion Large Language Models Alignment and Reinforcement Executor](https://arxiv.org/abs/2604.04215)；[2604.04215](https://arxiv.org/abs/2604.04215)
- [8.10 VRPO：方差约减偏好优化](/dlm-survey/s08_elbo_rl.html#citation-sources-12)：[LLaDA](https://arxiv.org/abs/2502.09992)；[VAE](https://arxiv.org/abs/1312.6114)；[DPO](https://arxiv.org/abs/2305.18290)；[LLaDA 1.5: Variance-Reduced Preference Optimization for Large Language Diffusion Models](https://arxiv.org/abs/2505.19223)；[2505.19223](https://arxiv.org/abs/2505.19223)
- [8.11 Uniform State Diffusion 的后训练：Diffusion Duality 路线 ⭐](/dlm-survey/s08_elbo_rl.html#citation-sources-13)：[VAE](https://arxiv.org/abs/1312.6114)；[DPO](https://arxiv.org/abs/2305.18290)；[Process supervision](https://arxiv.org/abs/2305.20050)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)；[The Diffusion Duality](https://arxiv.org/abs/2506.10892)；[2506.10892](https://arxiv.org/abs/2506.10892)
- [8.12 Uniform ELBO 梯度方差：量化分析](/dlm-survey/s08_elbo_rl.html#citation-sources-14)：[VAE](https://arxiv.org/abs/1312.6114)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[Process supervision](https://arxiv.org/abs/2305.20050)；[The Diffusion Duality](https://arxiv.org/abs/2506.10892)；[2506.10892](https://arxiv.org/abs/2506.10892)
- [8.13 UDM-GRPO：Uniform 离散扩散上的首个 RL 工作](/dlm-survey/s08_elbo_rl.html#citation-sources-15)：[VAE](https://arxiv.org/abs/1312.6114)；[VQ-VAE](https://arxiv.org/abs/1711.00937)；[DPO](https://arxiv.org/abs/2305.18290)；[RLHF / InstructGPT](https://arxiv.org/abs/2203.02155)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)；[UDM-GRPO: Stable and Efficient Group Relative Policy Optimization for Uniform Discrete Diffusion Models](https://arxiv.org/abs/2604.18518)；[2604.18518](https://arxiv.org/abs/2604.18518)
- [8.14 dLLM RL 技术全景对比](/dlm-survey/s08_elbo_rl.html#citation-sources-16)：[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[FS-DFM](https://arxiv.org/abs/2509.20624v5)；[VAE](https://arxiv.org/abs/1312.6114)；[DPO](https://arxiv.org/abs/2305.18290)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[Process supervision](https://arxiv.org/abs/2305.20050)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)；[Reward shaping](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf)

### 14 · 商业落地现状与行业实践

源文件：`content/series/dlm-survey/s09_commercial.html`

- [09  商业落地现状与行业实践](/dlm-survey/s09_commercial.html#s9)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [机制与验收：厂商速度如何进入选型](/dlm-survey/s09_commercial.html#mechanism-review)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [9.1 各大厂商布局](/dlm-survey/s09_commercial.html#citation-sources-3)：[LLaDA](https://arxiv.org/abs/2502.09992)
- [9.2 Gemini Diffusion → DiffusionGemma：从闭源实验到开源架构](/dlm-survey/s09_commercial.html#citation-sources-4)：[HumanEval](https://arxiv.org/abs/2107.03374)；[GPQA](https://arxiv.org/abs/2311.12022)
- [9.2b DiffusionGemma：Uniform State Diffusion 的机制与公开测量](/dlm-survey/s09_commercial.html#reading-section-5)：[Transformer](https://arxiv.org/abs/1706.03762)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[MMLU](https://arxiv.org/abs/2009.03300)；[GPQA](https://arxiv.org/abs/2311.12022)；[Neither Parallel Nor Sequential: How DiffusionGemma Actually Commits Tokens](https://arxiv.org/abs/2606.14620)；[The Diffusion Duality](https://arxiv.org/abs/2506.10892)；[2606.14620](https://arxiv.org/abs/2606.14620)；[2506.10892](https://arxiv.org/abs/2506.10892)
- [9.3 Mercury 2：首个商用 dLLM 推理模型](/dlm-survey/s09_commercial.html#citation-sources-6)：[Mercury: Ultra-Fast Language Models Based on Diffusion](https://arxiv.org/abs/2506.17298)；[2506.17298](https://arxiv.org/abs/2506.17298)
- [9.4 dLLM 推理吞吐的理论分析 ⭐](/dlm-survey/s09_commercial.html#citation-throughput-boundary)：[Mercury 原报告](https://arxiv.org/abs/2506.17298)；[DFlash](https://arxiv.org/abs/2602.06036)；[PagedAttention / vLLM](https://arxiv.org/abs/2309.06180)
- [9.5 速度-质量 Pareto 前沿分析 ⭐](/dlm-survey/s09_commercial.html#citation-sources-8)：[Scaling Beyond Masked Diffusion Language Models](https://arxiv.org/abs/2602.15014)；[2602.15014](https://arxiv.org/abs/2602.15014)
- [9.6 商业化关键技术指标对比](/dlm-survey/s09_commercial.html#citation-sources-9)：[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[FS-DFM](https://arxiv.org/abs/2509.20624v5)；[GSM8K](https://arxiv.org/abs/2110.14168)；[GPQA](https://arxiv.org/abs/2311.12022)

### 09 · 扩散语言模型方法比较与研究方向

源文件：`content/series/dlm-survey/s10_comparison.html`

- [10  扩散语言模型方法比较与研究方向](/dlm-survey/s10_comparison.html#s10)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [机制与验收：综合表保留证据层级](/dlm-survey/s10_comparison.html#mechanism-review)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [10.1 核心方法全景对比](/dlm-survey/s10_comparison.html#citation-sources-3)：[Flow Matching](https://arxiv.org/abs/2210.02747)；[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[Diffusion-LM](https://arxiv.org/abs/2205.14217)；[VAE](https://arxiv.org/abs/1312.6114)
- [10.2 DLM RL 训练方法对比](/dlm-survey/s10_comparison.html#citation-sources-4)：[VAE](https://arxiv.org/abs/1312.6114)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)
- [10.2.1 RL 方法理论深度对比 ⭐](/dlm-survey/s10_comparison.html#citation-sources-5)：[LLaDA](https://arxiv.org/abs/2502.09992)；[VAE](https://arxiv.org/abs/1312.6114)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)
- [10.3 未来方向判断](/dlm-survey/s10_comparison.html#citation-sources-6)：[Flow Matching](https://arxiv.org/abs/2210.02747)；[Rectified Flow](https://arxiv.org/abs/2209.03003)；[D3PM](https://arxiv.org/abs/2107.03006)；[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[SEDD](https://arxiv.org/abs/2310.16834)；[Diffusion-LM](https://arxiv.org/abs/2205.14217)；[Discrete Flow Matching](https://arxiv.org/abs/2407.15595v2)；[FS-DFM](https://arxiv.org/abs/2509.20624v5)；[Chinchilla](https://arxiv.org/abs/2203.15556)；[VAE](https://arxiv.org/abs/1312.6114)；[PPO](https://arxiv.org/abs/1707.06347)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)

### 10 · Looped Transformer 与 Latent Reasoning

源文件：`content/series/dlm-survey/s11_loop_transformer.html`

- [11  Looped Transformer 与 Latent Reasoning](/dlm-survey/s11_loop_transformer.html#s11)：[Transformer](https://arxiv.org/abs/1706.03762)；[Latent thoughts theory](https://arxiv.org/abs/2502.17416)
- [机制与验收：参数复用与计算深度](/dlm-survey/s11_loop_transformer.html#mechanism-review)：[Transformer](https://arxiv.org/abs/1706.03762)；[Universal Transformer](https://arxiv.org/abs/1807.03819)
- [本章目录](/dlm-survey/s11_loop_transformer.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [11.1 核心直觉：参数复用 vs 参数堆叠](/dlm-survey/s11_loop_transformer.html#s11-1)：[Universal Transformer](https://arxiv.org/abs/1807.03819)；[Transformer](https://arxiv.org/abs/1706.03762)
- [11.2 数学框架与核心理论](/dlm-survey/s11_loop_transformer.html#s11-2)：[Looped Transformer theory](https://arxiv.org/abs/2410.01405)；[Latent thoughts theory](https://arxiv.org/abs/2502.17416)；[Transformer](https://arxiv.org/abs/1706.03762)
- [11.3 复杂度类分析：为什么 CoT 不够](/dlm-survey/s11_loop_transformer.html#s11-3)：[Looped Transformer theory](https://arxiv.org/abs/2410.01405)；[Latent thoughts theory](https://arxiv.org/abs/2502.17416)；[Transformer](https://arxiv.org/abs/1706.03762)
- [11.4 与扩散模型的形式类比](/dlm-survey/s11_loop_transformer.html#s11-4)：[Universal Transformer](https://arxiv.org/abs/1807.03819)；[DDPM](https://arxiv.org/abs/2006.11239)；[Transformer](https://arxiv.org/abs/1706.03762)
- [11.5 核心论文：Ouro / LoopLM](/dlm-survey/s11_loop_transformer.html#s11-5)：[Transformer](https://arxiv.org/abs/1706.03762)；[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[VAE](https://arxiv.org/abs/1312.6114)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[MMLU](https://arxiv.org/abs/2009.03300)；[vLLM official docs](https://docs.vllm.ai/en/latest/)；[DAPO](https://arxiv.org/abs/2503.14476)；[Scaling Latent Reasoning via Looped Language Models](https://arxiv.org/abs/2510.25741)；[2510.25741](https://arxiv.org/abs/2510.25741)
- [11.6 核心论文：CCDD](/dlm-survey/s11_loop_transformer.html#s11-6)：[Transformer](https://arxiv.org/abs/1706.03762)；[MDLM](https://arxiv.org/abs/2406.07524)；[Coevolutionary Continuous Discrete Diffusion: Make Your Diffusion Language Model a Latent Reasoner](https://arxiv.org/abs/2510.03206)；[2510.03206](https://arxiv.org/abs/2510.03206)
- [11.7 扩散语言模型中的 Latent Reasoning（2024–2026）](/dlm-survey/s11_loop_transformer.html#s11-7)：[MDLM](https://arxiv.org/abs/2406.07524)；[LLaDA](https://arxiv.org/abs/2502.09992)；[Latent thoughts theory](https://arxiv.org/abs/2502.17416)；[VAE](https://arxiv.org/abs/1312.6114)；[Policy Gradient theorem](https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html)；[On the Reasoning Abilities of Masked Diffusion Language Models](https://arxiv.org/abs/2510.13117)；[LaDiR: Latent Diffusion Enhances LLMs for Text Reasoning](https://arxiv.org/abs/2510.04573)；[Diffusion Beats Autoregressive in Data-Constrained Settings](https://arxiv.org/abs/2507.15857)；[2510.13117](https://arxiv.org/abs/2510.13117)；[2510.04573](https://arxiv.org/abs/2510.04573)；[2507.15857](https://arxiv.org/abs/2507.15857)
- [11.8 Looped Transformer 深度解析](/dlm-survey/s11_loop_transformer.html#s11-8)：[Transformer](https://arxiv.org/abs/1706.03762)；[RMSNorm](https://arxiv.org/abs/1910.07467)；[Universal Transformer](https://arxiv.org/abs/1807.03819)；[VAE](https://arxiv.org/abs/1312.6114)；[ACT / ALOHA](https://arxiv.org/abs/2304.13705)；[GSM8K](https://arxiv.org/abs/2110.14168)；[LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling](https://arxiv.org/abs/2606.04438)；[Parcae: Scaling Laws For Stable Looped Language Models](https://arxiv.org/abs/2604.12946)；[Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models](https://arxiv.org/abs/2605.26733)；[LT2: Linear-Time Looped Transformers](https://arxiv.org/abs/2605.20670)；[Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models](https://arxiv.org/abs/2605.07721)；[Training-Free Looped Transformers](https://arxiv.org/abs/2605.23872)；[LoopRPT: Reinforcement Pre-Training for Looped Language Models](https://arxiv.org/abs/2603.19714)；[Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models](https://arxiv.org/abs/2602.10520)；[SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion](https://arxiv.org/abs/2602.11698)；[Simply Stabilizing the Loop via Fully Looped Transformer](https://arxiv.org/abs/2605.18797)；[Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers](https://arxiv.org/abs/2604.07822)；[Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning](https://arxiv.org/abs/2604.21999)；[How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models](https://arxiv.org/abs/2604.21106)；[2606.04438](https://arxiv.org/abs/2606.04438)；[2604.12946](https://arxiv.org/abs/2604.12946)；[2605.26733](https://arxiv.org/abs/2605.26733)；[2605.20670](https://arxiv.org/abs/2605.20670)；[2605.07721](https://arxiv.org/abs/2605.07721)；[2605.23872](https://arxiv.org/abs/2605.23872)；[2603.19714](https://arxiv.org/abs/2603.19714)；[2602.10520](https://arxiv.org/abs/2602.10520)；[2602.11698](https://arxiv.org/abs/2602.11698)；[2605.18797](https://arxiv.org/abs/2605.18797)；[2604.07822](https://arxiv.org/abs/2604.07822)；[2604.21999](https://arxiv.org/abs/2604.21999)；[2604.21106](https://arxiv.org/abs/2604.21106)
- [11.9 核心论文索引](/dlm-survey/s11_loop_transformer.html#s11-9)：[2510.25741](https://arxiv.org/abs/2510.25741)；[2602.11451](https://arxiv.org/abs/2602.11451)；[2605.21488](https://arxiv.org/abs/2605.21488)；[2502.17416](https://arxiv.org/abs/2502.17416)；[2604.07822](https://arxiv.org/abs/2604.07822)；[2410.01405](https://arxiv.org/abs/2410.01405)；[2604.12946](https://arxiv.org/abs/2604.12946)；[2605.26733](https://arxiv.org/abs/2605.26733)；[2603.19714](https://arxiv.org/abs/2603.19714)；[2606.04438](https://arxiv.org/abs/2606.04438)；[2605.07721](https://arxiv.org/abs/2605.07721)；[2605.23872](https://arxiv.org/abs/2605.23872)；[2602.11698](https://arxiv.org/abs/2602.11698)；[2605.20613](https://arxiv.org/abs/2605.20613)；[2510.03206](https://arxiv.org/abs/2510.03206)；[2510.13117](https://arxiv.org/abs/2510.13117)；[2412.06769](https://arxiv.org/abs/2412.06769)；[2505.10446](https://arxiv.org/abs/2505.10446)；[2510.04573](https://arxiv.org/abs/2510.04573)；[2510.09541](https://arxiv.org/abs/2510.09541)；[2605.29398](https://arxiv.org/abs/2605.29398)；[2602.06036](https://arxiv.org/abs/2602.06036)；[2605.10938](https://arxiv.org/abs/2605.10938)；[2510.01329](https://arxiv.org/abs/2510.01329)
- [11.10 与 dLLM 项目的关联启示](/dlm-survey/s11_loop_transformer.html#s11-10)：[Transformer](https://arxiv.org/abs/1706.03762)；[GRPO / DeepSeekMath](https://arxiv.org/abs/2402.03300)；[SWE-bench](https://arxiv.org/abs/2310.06770)；[DAPO](https://arxiv.org/abs/2503.14476)

### 13 · VAE 原理、发展脉络与主要变体

源文件：`content/series/dlm-survey/s12_vae.html`

- [12  VAE 原理、发展脉络与主要变体](/dlm-survey/s12_vae.html#s12)：[VAE](https://arxiv.org/abs/1312.6114)
- [机制与验收：连续密度与离散码本](/dlm-survey/s12_vae.html#mechanism-review)：[RQ-VAE](https://arxiv.org/abs/2203.01941)；[FSQ](https://arxiv.org/abs/2309.15505)；[MAGVIT-v2 / LFQ](https://arxiv.org/abs/2310.05737)；[Latent Diffusion](https://arxiv.org/abs/2112.10752)；[ACT / ALOHA](https://arxiv.org/abs/2304.13705)；[CVAE](https://proceedings.neurips.cc/paper/2015/hash/8d55a249e6baa5c06772297520da2051-Abstract.html)；[Auto-Encoding Variational Bayes](https://arxiv.org/abs/1312.6114)；[VQ-VAE](https://arxiv.org/abs/1711.00937)
- [本章目录](/dlm-survey/s12_vae.html)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [12.1 核心原理与 ELBO](/dlm-survey/s12_vae.html#s12-1)：[VAE](https://arxiv.org/abs/1312.6114)
- [12.2 三大关键问题](/dlm-survey/s12_vae.html#s12-2)：[InfoVAE](https://arxiv.org/abs/1706.02262)；[VampPrior](https://arxiv.org/abs/1705.07120)；[Transformer](https://arxiv.org/abs/1706.03762)；[VAE-GAN](https://arxiv.org/abs/1512.09300)
- [12.3 六阶段发展脉络](/dlm-survey/s12_vae.html#s12-3)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [12.4 VAE 家族：连续路线](/dlm-survey/s12_vae.html#s12-4)：[VAE](https://arxiv.org/abs/1312.6114)；[β-VAE](https://openreview.net/forum?id=Sy2fzU9gl)；[CVAE](https://proceedings.neurips.cc/paper/2015/hash/8d55a249e6baa5c06772297520da2051-Abstract.html)；[InfoVAE](https://arxiv.org/abs/1706.02262)；[WAE](https://arxiv.org/abs/1711.01558)；[VampPrior](https://arxiv.org/abs/1705.07120)；[Flow-VAE](https://arxiv.org/abs/1505.05770)；[ACT / ALOHA](https://arxiv.org/abs/2304.13705)
- [12.5 VAE 家族：离散量化路线（重点展开）](/dlm-survey/s12_vae.html#s12-5)：[VQ-VAE](https://arxiv.org/abs/1711.00937)；[RQ-VAE](https://arxiv.org/abs/2203.01941)；[FSQ](https://arxiv.org/abs/2309.15505)；[MAGVIT-v2 / LFQ](https://arxiv.org/abs/2310.05737)；[Open-MAGVIT2](https://arxiv.org/abs/2409.04410)；[Transformer](https://arxiv.org/abs/1706.03762)；[VAE](https://arxiv.org/abs/1312.6114)；[Latent Diffusion](https://arxiv.org/abs/2112.10752)；[DALL-E](https://arxiv.org/abs/2102.12092)；[Parti](https://arxiv.org/abs/2206.10789)；[LlamaGen](https://arxiv.org/abs/2406.06525)
- [12.6 VAE 家族：层级高性能与先验增强](/dlm-survey/s12_vae.html#s12-6)：[NVAE](https://arxiv.org/abs/2007.03898)；[Ladder VAE](https://arxiv.org/abs/1602.02282)；[BIVA](https://arxiv.org/abs/1902.02102)；[Gumbel-Softmax](https://arxiv.org/abs/1611.01144)；[VAE-GAN](https://arxiv.org/abs/1512.09300)；[VAE](https://arxiv.org/abs/1312.6114)；[Flow-VAE](https://arxiv.org/abs/1505.05770)
- [12.7 VAE 在现代生成系统中的角色（重点展开）](/dlm-survey/s12_vae.html#s12-7)：[Latent Diffusion](https://arxiv.org/abs/2112.10752)；[DALL-E](https://arxiv.org/abs/2102.12092)；[Parti](https://arxiv.org/abs/2206.10789)；[LlamaGen](https://arxiv.org/abs/2406.06525)；[MAGVIT-v2 / LFQ](https://arxiv.org/abs/2310.05737)；[ACT / ALOHA](https://arxiv.org/abs/2304.13705)；[REPA-E](https://arxiv.org/abs/2504.10483)；[Transformer](https://arxiv.org/abs/1706.03762)；[VAE](https://arxiv.org/abs/1312.6114)；[VQ-VAE](https://arxiv.org/abs/1711.00937)；[RQ-VAE](https://arxiv.org/abs/2203.01941)；[FSQ](https://arxiv.org/abs/2309.15505)；[Open-MAGVIT2](https://arxiv.org/abs/2409.04410)；[NVAE](https://arxiv.org/abs/2007.03898)；[Chameleon](https://arxiv.org/abs/2405.09818)；[ViT](https://arxiv.org/abs/2010.11929)；[BLIP-2](https://arxiv.org/abs/2301.12597)；[Flamingo](https://arxiv.org/abs/2204.14198)；[CVAE](https://proceedings.neurips.cc/paper/2015/hash/8d55a249e6baa5c06772297520da2051-Abstract.html)；[Sora technical report](https://openai.com/index/video-generation-models-as-world-simulators/)
- [12.8 核心论文索引](/dlm-survey/s12_vae.html#s12-8)：[VAE](https://arxiv.org/abs/1312.6114)；[β-VAE](https://openreview.net/forum?id=Sy2fzU9gl)；[CVAE](https://proceedings.neurips.cc/paper/2015/hash/8d55a249e6baa5c06772297520da2051-Abstract.html)；[InfoVAE](https://arxiv.org/abs/1706.02262)；[WAE](https://arxiv.org/abs/1711.01558)；[VQ-VAE](https://arxiv.org/abs/1711.00937)；[VQ-VAE-2](https://arxiv.org/abs/1906.00446)；[DALL-E (dVAE)](https://arxiv.org/abs/2102.12092)；[RQ-VAE](https://arxiv.org/abs/2203.01941)；[KL-VAE / LDM](https://arxiv.org/abs/2112.10752)；[NVAE](https://arxiv.org/abs/2007.03898)；[Ladder VAE](https://arxiv.org/abs/1602.02282)；[VampPrior](https://arxiv.org/abs/1705.07120)；[MAGVIT-v2 / LFQ](https://arxiv.org/abs/2310.05737)；[FSQ](https://arxiv.org/abs/2309.15505)；[Open-MAGVIT2](https://arxiv.org/abs/2409.04410)；[ACT / ALOHA](https://arxiv.org/abs/2304.13705)；[LlamaGen](https://arxiv.org/abs/2406.06525)；[REPA-E](https://arxiv.org/abs/2504.10483)

### Harbor 评测体系与研究进展

源文件：`content/posts/harbor-framework-guide/index.html`

- [主要判断](/harbor-framework-guide/#summary)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [评测项目](/harbor-framework-guide/#summary)：[[5]](/harbor-framework-guide/#cite-5)；[[6]](/harbor-framework-guide/#cite-6)；[[7]](/harbor-framework-guide/#cite-7)；[[8]](/harbor-framework-guide/#cite-8)
- [近期变化](/harbor-framework-guide/#summary)：[[4]](/harbor-framework-guide/#cite-4)；[[5]](/harbor-framework-guide/#cite-5)；[[17]](/harbor-framework-guide/#cite-17)
- [最新评测概览](/harbor-framework-guide/#team-map)：[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[4.1 release](https://github.com/harbor-framework/terminal-bench/releases/tag/v4.1.0)；[更新与重评分](https://www.tbench.ai/news/terminal-bench-4-1)；[5.0 milestone](https://github.com/harbor-framework/terminal-bench/milestone/3)；[0.1 release](https://github.com/harbor-framework/terminal-bench-science/releases/tag/v0.1.0)；[当前征集进度](https://www.terminal-bench-science.ai/contribute)；[开发集合](https://github.com/harbor-framework/terminal-bench-science/blob/45195b2af0653ddc12d43838d9096add9f52acf2/README.md)；[1.4 release](https://github.com/harbor-framework/harbor-index/releases/tag/harbor-index-1.4)；[提交协议](https://github.com/harbor-framework/harbor-index/blob/5399ea1026fb2c7fc384cf8acd91a7d10fc943f3/README.md)；[方法与研究](https://arxiv.org/html/2609.04298v1)；[当前任务合同](https://github.com/harbor-framework/terminal-bench-challenges/blob/578b75ffe20944faba321b8a0a596684428c19cb/README.md)；[首发探索](https://www.tbench.ai/news/terminal-bench-challenges)；[首发观察](https://www.tbench.ai/news/terminal-bench-challenges)
- [Terminal-Bench：4.1 修订与 5.0 计划](/harbor-framework-guide/#terminal)：[[16]](/harbor-framework-guide/#cite-16)；[[5]](/harbor-framework-guide/#cite-5)
- [符合图纸的三维实体也应通过](/harbor-framework-guide/#terminal)：[查看官方 sketch 路线试验](https://hub.harborframework.com/jobs/7595dfd2-22f0-4b03-81a9-c3c22b6ae047/trials/3e77fbd3-87c2-439c-9554-30cf284ba538)；[查看官方 primitives 路线试验](https://hub.harborframework.com/jobs/5aebbab5-1f8f-4cdb-8073-c6ce785a930d/trials/abacdb00-da18-484c-8c29-2d58aa0b3bcd)；[[5]](/harbor-framework-guide/#cite-5)
- [音乐风格允许合理的延迟解决](/harbor-framework-guide/#terminal)：[[5]](/harbor-framework-guide/#cite-5)；[[10]](/harbor-framework-guide/#cite-10)
- [Science：科研工作流与版本进度](/harbor-framework-guide/#science)：[[6]](/harbor-framework-guide/#cite-6)；[[18]](/harbor-framework-guide/#cite-18)；[[11]](/harbor-framework-guide/#cite-11)；[[36]](/harbor-framework-guide/#cite-36)
- [去除 ambient RNA，同时保留稀有与连续生物状态](/harbor-framework-guide/#science)：[[37]](/harbor-framework-guide/#cite-37)；[[11]](/harbor-framework-guide/#cite-11)；[[36]](/harbor-framework-guide/#cite-36)
- [Challenges：长程项目与性能验收](/harbor-framework-guide/#challenges)：[SGLang / RadixAttention](https://arxiv.org/abs/2312.07104)；[[7]](/harbor-framework-guide/#cite-7)；[[19]](/harbor-framework-guide/#cite-19)
- [先让 logprobs 正确，再讨论吞吐](/harbor-framework-guide/#challenges)：[[7]](/harbor-framework-guide/#cite-7)；[[19]](/harbor-framework-guide/#cite-19)
- [全测试通过仍只是性能比较的前置条件](/harbor-framework-guide/#challenges)：[[7]](/harbor-framework-guide/#cite-7)
- [HarborIndex：任务筛选与评测覆盖](/harbor-framework-guide/#index)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [从候选筛选到正式 1.4](/harbor-framework-guide/#index)：[[13]](/harbor-framework-guide/#cite-13)；[[8]](/harbor-framework-guide/#cite-8)；[[38]](/harbor-framework-guide/#cite-38)
- [Adapters：降低重复集成，保留原 benchmark 的语义](/harbor-framework-guide/#index)：[[12]](/harbor-framework-guide/#cite-12)；[[13]](/harbor-framework-guide/#cite-13)
- [研究规模与结果的适用范围](/harbor-framework-guide/#index)：[[13]](/harbor-framework-guide/#cite-13)
- [外部评测覆盖：88 个适配目录](/harbor-framework-guide/#adapter-coverage)：[GPQA](https://arxiv.org/abs/2311.12022)；[[12]](/harbor-framework-guide/#cite-12)；[[44]](/harbor-framework-guide/#cite-44)；[aa-lcr](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/aa-lcr)；[abc-bench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/abc-bench)；[ace-bench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/ace-bench)；[adebench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/adebench)；[aider_polyglot](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/aider_polyglot)；[aime](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/aime)；[algotune](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/algotune)；[arc_agi_2](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/arc_agi_2)；[autocodebench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/autocodebench)；[bfcl](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/bfcl)；[bigcodebench_hard](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/bigcodebench_hard)；[bird_bench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/bird_bench)；[bixbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/bixbench)；[canitedit](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/canitedit)；[clbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/clbench)；[codepde](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/codepde)；[compilebench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/compilebench)；[contractbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/contractbench)；[cooperbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/cooperbench)；[crmarena](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/crmarena)；[crustbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/crustbench)；[cybergym](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/cybergym)；[dabstep](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/dabstep)；[dacode](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/dacode)；[deepsynth](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/deepsynth)；[deveval](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/deveval)；[devopsgym](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/devopsgym)；[discoverphysics](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/discoverphysics)；[ds1000](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/ds1000)；[evoeval](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/evoeval)；[featbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/featbench)；[featurebench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/featurebench)；[financeagent](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/financeagent)；[frontier-cs-algorithm](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/frontier-cs-algorithm)；[gaia](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/gaia)；[gaia2](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/gaia2)；[gdb](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/gdb)；[gpqa-diamond](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/gpqa-diamond)；[gso](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/gso)；[hle](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/hle)；[humanevalfix](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/humanevalfix)；[ineqmath](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/ineqmath)；[kramabench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/kramabench)；[kumo](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/kumo)；[labbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/labbench)；[lawbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/lawbench)；[livecodebench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/livecodebench)；[llmsr_bench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/llmsr_bench)；[locomo](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/locomo)；[medagentbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/medagentbench)；[ml_dev_bench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/ml_dev_bench)；[mlgym-bench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/mlgym-bench)；[mmau](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/mmau)；[mmmlu](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/mmmlu)；[multi-swe-bench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/multi-swe-bench)；[omnimath](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/omnimath)；[osworld](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/osworld)；[pixiu](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/pixiu)；[programbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/programbench)；[qcircuitbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/qcircuitbench)；[quixbugs](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/quixbugs)；[reasoning-gym](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/reasoning-gym)；[refav](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/refav)；[replicationbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/replicationbench)；[research-code-bench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/research-code-bench)；[rexbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/rexbench)；[satbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/satbench)；[scicode](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/scicode)；[scienceagentbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/scienceagentbench)；[seal0](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/seal0)；[simpleqa](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/simpleqa)；[sldbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/sldbench)；[spider2-dbt](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/spider2-dbt)；[spreadsheetbench-verified](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/spreadsheetbench-verified)；[strongreject](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/strongreject)；[swebench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/swebench)；[swebench_multilingual](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/swebench_multilingual)；[swebenchpro](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/swebenchpro)；[swegym](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/swegym)；[swelancer](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/swelancer)；[swesmith](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/swesmith)；[swtbench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/swtbench)；[tau3-bench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/tau3-bench)；[textarena](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/textarena)；[theagentcompany](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/theagentcompany)；[usaco](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/usaco)；[webgen_bench](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/webgen_bench)；[widesearch](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src/widesearch)；[README](https://github.com/harbor-framework/adapters/blob/40b140eab2aae7375b2369aeddd2f8b3f872e2da/README.md)；[固定提交 src 目录](https://github.com/harbor-framework/adapters/tree/40b140eab2aae7375b2369aeddd2f8b3f872e2da/src)
- [社区数据资源：scalingX](/harbor-framework-guide/#scalingx)：[scalingX](https://huggingface.co/scalingX)；[[45]](/harbor-framework-guide/#cite-45)；[[46]](/harbor-framework-guide/#cite-46)；[[50]](/harbor-framework-guide/#cite-50)；[[47]](/harbor-framework-guide/#cite-47)；[[48]](/harbor-framework-guide/#cite-48)；[[49]](/harbor-framework-guide/#cite-49)；[[53]](/harbor-framework-guide/#cite-53)；[[54]](/harbor-framework-guide/#cite-54)；[[55]](/harbor-framework-guide/#cite-55)；[lifescience_agingbench](https://huggingface.co/datasets/scalingX/lifescience_agingbench/tree/071ab45e90e54b3d4c78e3578d24338e78d3f040)；[life-sciences-taskset](https://huggingface.co/datasets/scalingX/life-sciences-taskset/tree/804b91663803854f581f273ba77c6a3cab8d4282)；[cell-response-bench](https://huggingface.co/datasets/scalingX/cell-response-bench/tree/c0567cd3ddd339a1fe121cdda075bf023fe17e5f)；[repo2rlenv-ml-rl-bench](https://huggingface.co/datasets/scalingX/repo2rlenv-ml-rl-bench/tree/e6eb9b291e994877b0439ac0ace6f8ac19ddf499)；[cancer-swe-envs](https://huggingface.co/datasets/scalingX/cancer-swe-envs/tree/9f5135c0c35b8905b8b0482e84e75686e04e5cb1)；[cancer-swe-envs-100repos](https://huggingface.co/datasets/scalingX/cancer-swe-envs-100repos/tree/00495adb646250703ff5c9566455c3a60adf58e0)；[cancer-swe-envs-1000repos](https://huggingface.co/datasets/scalingX/cancer-swe-envs-1000repos/tree/14b05b9e869e750defd7080b780d890c33685985)；[lifesci-single-cell-spatial-swe-envs](https://huggingface.co/datasets/scalingX/lifesci-single-cell-spatial-swe-envs/tree/8e6a1aca6eb97c45e9338895faed4fcae290fdfd)；[lifesci-structural-biology-swe-envs](https://huggingface.co/datasets/scalingX/lifesci-structural-biology-swe-envs/tree/a813da0cdfe5e500943ccf585273c548e3b31094)；[lifesci-drug-discovery-swe-envs](https://huggingface.co/datasets/scalingX/lifesci-drug-discovery-swe-envs/tree/857c6eb2ed4677d82dd8f246b4456deb1f9d94ac)；[lifesci-neuroscience-swe-envs](https://huggingface.co/datasets/scalingX/lifesci-neuroscience-swe-envs/tree/46c1bf9fbe0ed350b7123977a2498e023f700e0c)；[lifesci-immunology-microbiome-swe-envs](https://huggingface.co/datasets/scalingX/lifesci-immunology-microbiome-swe-envs/tree/040b6c37d95f3627f1922d18535e652606164184)；[lifesci-clinical-health-swe-envs](https://huggingface.co/datasets/scalingX/lifesci-clinical-health-swe-envs/tree/4aea53729a8612fcd16b2f4b71e4b2cc9faa7187)；[lifesci-genomics-tools-swe-envs](https://huggingface.co/datasets/scalingX/lifesci-genomics-tools-swe-envs/tree/b935041b247a1b46d365f2830955c2ec65cf5f2b)；[lifesci-systems-biology-swe-envs](https://huggingface.co/datasets/scalingX/lifesci-systems-biology-swe-envs/tree/f9c6a49b8345aac0acb163e036e53ae26e6f92d1)；[lifesci-medical-imaging-pathology-swe-envs](https://huggingface.co/datasets/scalingX/lifesci-medical-imaging-pathology-swe-envs/tree/e204b09edb4944c159f0d990471f57f76e5b7eab)；[lifesci-epigenomics-swe-envs](https://huggingface.co/datasets/scalingX/lifesci-epigenomics-swe-envs/tree/5a5d332bfc94ea582550764d8330bd3c13443b4a)；[cell2location-435](https://huggingface.co/datasets/scalingX/lifesci-single-cell-spatial-swe-envs/blob/8e6a1aca6eb97c45e9338895faed4fcae290fdfd/tasks/BayraktarLab__cell2location-435/instruction.md)；[上游 PR](https://github.com/BayraktarLab/cell2location/pull/435)；[[51]](/harbor-framework-guide/#cite-51)；[[52]](/harbor-framework-guide/#cite-52)
- [Harbor：近期更新及迁移影响](/harbor-framework-guide/#progress)：[[1]](/harbor-framework-guide/#cite-1)；[[3]](/harbor-framework-guide/#cite-3)；[[4]](/harbor-framework-guide/#cite-4)；[正式 changelog](https://github.com/harbor-framework/harbor/blob/ec6aeab7fe0eb51df52b4e72c524daf5ea9cc5f4/docs-mintlify/changelog.mdx)
- [服务端执行的关键边界](/harbor-framework-guide/#server)：[[31]](/harbor-framework-guide/#cite-31)；[[15]](/harbor-framework-guide/#cite-15)
- [执行机制要点](/harbor-framework-guide/#architecture)：[[2]](/harbor-framework-guide/#cite-2)；[[21]](/harbor-framework-guide/#cite-21)；[[22]](/harbor-framework-guide/#cite-22)；[[24]](/harbor-framework-guide/#cite-24)；[[4]](/harbor-framework-guide/#cite-4)；[[23]](/harbor-framework-guide/#cite-23)；[src/harbor/trial/single_step.py · L36–56](https://github.com/harbor-framework/harbor/blob/ec6aeab7fe0eb51df52b4e72c524daf5ea9cc5f4/src/harbor/trial/single_step.py#L36-L56)
- [评分可靠性：隔离、异常与实际案例](/harbor-framework-guide/#verification)：[[25]](/harbor-framework-guide/#cite-25)；[src/harbor/environments/base.py · L71–84](https://github.com/harbor-framework/harbor/blob/ec6aeab7fe0eb51df52b4e72c524daf5ea9cc5f4/src/harbor/environments/base.py#L71-L84)；[[26]](/harbor-framework-guide/#cite-26)；[packages/rewardkit/src/rewardkit/sandbox.py · L70–88](https://github.com/harbor-framework/harbor/blob/ec6aeab7fe0eb51df52b4e72c524daf5ea9cc5f4/packages/rewardkit/src/rewardkit/sandbox.py#L70-L88)；[[17]](/harbor-framework-guide/#cite-17)
- [代表案例：secure-python-worker](/harbor-framework-guide/#secure-case)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [输入整数行，交付一个 Python 文件](/harbor-framework-guide/#secure-case)：[[27]](/harbor-framework-guide/#cite-27)；[examples/tasks/secure-python-worker/tests/check.py · L27–45](https://github.com/harbor-framework/harbor/blob/ec6aeab7fe0eb51df52b4e72c524daf5ea9cc5f4/examples/tasks/secure-python-worker/tests/check.py#L27-L45)
- [异常策略与统计分母](/harbor-framework-guide/#errors)：[[28]](/harbor-framework-guide/#cite-28)；[src/harbor/models/trial/result.py · L140–148](https://github.com/harbor-framework/harbor/blob/ec6aeab7fe0eb51df52b4e72c524daf5ea9cc5f4/src/harbor/models/trial/result.py#L140-L148)；[[4]](/harbor-framework-guide/#cite-4)
- [持续评测：轨迹与重评分](/harbor-framework-guide/#trajectory)：[[29]](/harbor-framework-guide/#cite-29)；[[4]](/harbor-framework-guide/#cite-4)；[[30]](/harbor-framework-guide/#cite-30)；[[9]](/harbor-framework-guide/#cite-9)
- [交互任务与优化示例](/harbor-framework-guide/#interaction)：无就近出处链接；需结合父节/目录/自拟示例判断。
- [多步骤：文件系统继续，会话默认重新开始](/harbor-framework-guide/#interaction)：[[32]](/harbor-framework-guide/#cite-32)
- [模拟用户：target 通过交流获得目标](/harbor-framework-guide/#interaction)：[[33]](/harbor-framework-guide/#cite-33)；[[34]](/harbor-framework-guide/#cite-34)
- [Cookbook：reward 可以进入 harness 或参数优化](/harbor-framework-guide/#interaction)：[AgentBench](https://arxiv.org/abs/2308.03688)；[[14]](/harbor-framework-guide/#cite-14)
- [用任务反馈修订 Agent harness](/harbor-framework-guide/#interaction)：[AgentBench](https://arxiv.org/abs/2308.03688)；[[35]](/harbor-framework-guide/#cite-35)
- [实验与结果报告](/harbor-framework-guide/#practice)：[HumanEval](https://arxiv.org/abs/2107.03374)；[[9]](/harbor-framework-guide/#cite-9)；[[36]](/harbor-framework-guide/#cite-36)
- [研究边界与后续观察](/harbor-framework-guide/#limits)：无就近出处链接；需结合父节/目录/自拟示例判断。

## 查看与验证

- 本地预览：http://127.0.0.1:8183/blog/；来源总表：http://127.0.0.1:8183/blog/references/。
- 检查：`make check OUTPUT=/tmp/my-blogs-citation-build`、`scripts/citations.py check`、`scripts/organization.py check --output /tmp/my-blogs-citation-build`、`docs/verify-content-migration.py --require-clean`。
- 浏览器：63 个修改页面 × 390/768/1440px = 189 次检查，HTTP 状态、引用 URL 格式与引用文字横向边界均通过；详见 [浏览器记录](citation-browser-validation-20261114.json)。该批布局检查屏蔽外部资源，不用于证明 MathJax/CDN 可用性。
- 实际点击：文献总表 MOPD → 当前 OPD 章节 → 2606.30406v1 原论文，标题对应正确；浏览器返回恢复章节来源锚点。DFM/FS-DFM 的当前论文链接也已实际打开核对。
- 本次为本地修改，尚未提交或发布。
