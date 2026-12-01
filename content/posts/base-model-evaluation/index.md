---
title: "基模评测综述：能力分类、代表性基准与评分方法"
---

这里讨论预训练后的文本基模（base checkpoint）。读它的评测报告，先区分两件事：**题目要求什么能力，模型用什么方式完成任务。** 前者可以是知识、数学推理或编程，后者可以是给候选答案打分、一次性生成结果，或在环境中根据反馈连续行动。

## 基模评测的分类与代表性基准 {#overview}

| 评测方向 | 主要问题 | 代表性基准 | 成绩回答什么 |
| --- | --- | --- | --- |
| 语言建模 | 给定前文，模型给语料中实际出现的下一个 token 多大概率？ | WikiText | 平均负对数似然或困惑度（PPL），越低表示预测越贴合该语料 |
| 通用能力（General） | 能否理解情境、调用知识并完成推理？ | HellaSwag（常识）、MMLU 和 C-Eval（学科知识）、GSM8K（数学） | 在指定题型和提示下，有多少题选对或答对 |
| 代码能力（Coding） | 能否将规格转成符合要求的程序？ | HumanEval（函数补全）、LiveCodeBench（竞赛代码生成） | 一次或多次生成中，出现通过测试的程序的概率 |
| 智能体评测（Agent） | 能否通过观察、行动和反馈完成环境中的目标？ | WebArena（网页）、SWE-bench Verified 的 agent 跑法（仓库修复） | 模型配合给定工具和执行框架，在预算内完成任务的比例 |

**语言建模是最贴近预训练目标的一层。** 在留出语料上，逐位置计算真实下一个 token 的 logprob，取负均值得到损失，再取指数得到 PPL。若平均损失为 ln(4)，则 PPL＝4。比较两个数值时要核对语料、分词和上下文窗口。进入能力评测后，计分单位随之改变：MMLU 的分母是题目数，语言建模损失的分母是计分 token 数。[Merity 等，WikiText 原始论文](https://arxiv.org/abs/1609.07843v1)

**General 内部还要按能力和语言拆开看。** HellaSwag 让模型从四个后续情节中选出合理延续，主要看常识推断。C-Eval 用中文学科考试题考查知识与推理。两者都可以报告选择题正确率，但中文专业术语的掌握程度和日常事件的理解程度，需要各自的题目提供证据。长上下文也可以作为横跨问答、摘要和代码的独立维度，LongBench 就按多种任务考查长输入的使用能力。[HellaSwag 论文](https://aclanthology.org/P19-1472/) · [C-Eval 论文](https://arxiv.org/abs/2305.08322) · [LongBench 论文](https://arxiv.org/abs/2308.14508)

**Coding 与 Agent 有交集。** HumanEval 的评测器会执行代码，但在一次标准补全中，模型只提交一份函数体。若模型可以看报错、查文件、改代码再测试，执行结果就成了它下一步决策的输入。这是 SWE-bench 常见 agent 配置与函数补全的关键区别。对于只支持文本续写的基模，框架还要解析动作并回传观察，因此 agent 成绩同时受 checkpoint、工具和预算影响。

### 六个真实基准的运行与判分对照 {#protocols}

| 基准与实例 | 模型接收 → 交付 | 单题判据 | 汇总指标 |
| --- | --- | --- | --- |
| MMLU · 抽象代数第 1 题 | 示例与四选一题 → 候选字母分数 | 最高分字母命中标签 | Accuracy |
| GSM8K · Janet 的鸭蛋 | 应用题 → 自由生成解答 | 提取的答案串匹配参考值 | Accuracy |
| HumanEval/0 · 数值距离 | 函数签名和说明 → 函数体 | 一个候选通过整组测试 | pass@k |
| LiveCodeBench · 1873_A | 竞赛题面 → 可执行程序 | 在给定资源内通过测例 | 指定题集的 pass@1 等 |
| WebArena · 0 和 565 | 指令和网页 → 一串动作及最终回答 | 核对回答，或读取指定页面内容 | 任务成功率 |
| SWE-bench Verified · Astropy 12907 | issue 和仓库版本 → 补丁 | 修好目标用例，并通过指定回归检查 | resolved % |

**三道完整实例可直接在本页试做。** 每题先给出模型可见的信息，展开后可对照作答与判分。题面使用中文转述，保留原题的条件和数值。文中的候选答案与浏览器操作路线是教学示例。

- [General · 算出 Janet 每天卖鸭蛋的收入](#instance-gsm8k)
- [Coding · 提交一份通过六组输入的排序程序](#instance-short-sort)
- [Agent · 在商店后台查出年度销量冠军](#instance-webarena)

## General · 通用知识与推理 {#general}

同样是数学问题，选择题只要求识别正确选项，开放式应用题还要求自行生成最终答案。下面两题可以看出这个差别怎样进入成绩。

### MMLU · 学科知识与选项概率 {#mmlu}

MMLU 的 `abstract_algebra` 测试集首题问：在有理数域中加入 √2、√3 和 √18，扩张次数是多少？四个选项依次为 **A＝0、B＝4、C＝2、D＝6**。√18 等于 3√2，所以只需考虑前两个根式。先加入 √2 得到二次扩张，再加入不属于该域的 √3，次数再乘 2，得到 4。数据标签为 B。[OpenAI 整理的 MMLU 题表，第 0 行](https://openaipublic.blob.core.windows.net/simple-evals/mmlu.csv)

原始评测脚本默认放入同学科的 5 道带答案示例，在测试题的 `Answer:` 处读取下一 token 的预测。它比较带前导空格的四个候选字母，取最高者，与标签比较。即使模型倾向续写一段解释，也可以从该位置读出它在四个选项中的偏好。原脚本把各科目的逐题结果合并后取平均，每道题权重相同。[Hendrycks 等，MMLU 原始评测脚本](https://github.com/hendrycks/test/blob/master/evaluate.py)

**从 logit 到 logprob。** 固定上述提示词，记词表中第 i 个 token 的原始分数为 zᵢ。对全词表取 softmax 得到概率 pᵢ，取自然对数即为 logprob。等价地，每个 logit 都减去同一个数：`log pᵢ = zᵢ − log(Σⱼ exp(zⱼ))`。因此最高分选项在变换前后相同。

为便于手算，假设四个候选的 logits 分别是 0、2、1、0，只在四项中归一化。分母约为 12.107，得到下面这组**教学数值**。

| 候选 | logit | 四选一条件概率 | 条件概率的自然对数 |
| --- | ---: | ---: | ---: |
| A | 0 | 8.26% | −2.494 |
| B | 2 | 61.03% | −0.494 |
| C | 1 | 22.45% | −1.494 |
| D | 0 | 8.26% | −2.494 |

本题预测 B，标签 B，计 **1 分**。61.03% 的分母仅含四个字母；模型输出层的原始概率还要把其他 token 放入分母。两种算法选出的字母相同。这个例子也说明了三个量的区别：logit 表示相对偏好，概率取决于归一化范围，判题得分取决于标签。

### GSM8K · 数学推理与答案提取 {#gsm8k}

#### 完整实例 · Janet 的鸭蛋 {#instance-gsm8k}

**来源**　GSM8K，main 测试集，`test.jsonl` 第 1 条。[OpenAI 原始样本](https://github.com/openai/grade-school-math/blob/master/grade_school_math/data/test.jsonl)

> **给模型的完整题面（中文转述）**　Janet 家的鸭子每天下 16 个蛋。她每天早饭吃掉 3 个，再拿 4 个烤松饼送给朋友。剩下的鲜鸭蛋当天全部拿到农贸市场，每个卖 2 美元。她每天在市场卖鸭蛋能收入多少美元？

先写一份完整回答，末行用 `#### 数字` 给出结果。题目里有两个可能被当成终值的量：剩余蛋数和销售收入，注意问题所问的单位。

<details markdown="1">
<summary>查看示例作答、标准答案和三种判分结果</summary>

**示例作答**

```text
每天拿去卖的鸭蛋有 16 − 3 − 4 = 9 个。
每个卖 2 美元，所以每天收入 9 × 2 = 18 美元。
#### 18
```

**判分**　原始判分器从候选回答和参考解中各取第一个符合 `#### 数值` 格式的片段，移除数字中的逗号，再比较字符串。参考解提取为 `18`。因此上面的回答得 1 分。这项检查只读取匹配到的答案。[OpenAI 答案提取与比较](https://github.com/openai/grade-school-math/blob/master/grade_school_math/dataset.py)

| 候选末尾 | 提取结果 | 本题得分 |
| --- | --- | ---: |
| `#### 18` | `18` | 1 |
| `所以是 18 美元。` | 没有匹配项 | 0 |
| `#### 18.0` | `18.0` | 0 |

</details>

同样价值 18 美元，写作整数、小数或自然语言时，原始提取器的结果可能不同。比较基模时，示例数、提示词是否展示解题步骤、答案提取器都应随成绩一起记录。

## Coding · 程序生成与执行判分 {#coding}

代码生成至少有两种交付物。函数补全给定调用接口，测试程序负责传参；竞赛编程通常还要求候选程序处理输入、输出和多组用例。两者都能用 pass@k，真正决定单份候选成败的是各自的测试协议。

### HumanEval · 函数补全与 pass@k {#humaneval}

`HumanEval/0` 的入口是 `has_close_elements(numbers, threshold)`。给定浮点数列表，判断是否存在两个不同位置，其数值距离**严格小于**阈值。模型能看到函数签名、说明和示例；生成结束后，评测器将函数体与测试拼接起来执行。[OpenAI，HumanEval 原始题集](https://github.com/openai/human-eval/blob/master/data/HumanEval.jsonl.gz)

一份可提交的函数体如下。排序后，存在满足条件的数对时，一定也存在满足条件的相邻数对。

```python
    ordered = sorted(numbers)
    return any(b - a < threshold for a, b in zip(ordered, ordered[1:]))
```

这道题有一个容易漏掉的测试：列表中两个不同位置都等于 2.0，阈值是 0.1。它们的距离为 0，因此应返回 True。如果候选先用 `set(numbers)` 去重，就会丢掉这个数对。一份提交只要有一个断言失败，该候选就记为失败。评测器可以执行很多份候选，单份候选在生成时并不会自动看到测试反馈。[OpenAI，HumanEval 执行入口](https://github.com/openai/human-eval/blob/master/human_eval/execution.py)

**从单份提交到 pass@k。** 假设同一题独立采样 n＝5 份，其中 c＝2 份通过。任选一份的通过比例是 2/5，即 40%。任选两份共有 10 种组合，其中两份都失败的组合有 3 种，所以 pass@2 的估计为 1 − 3/10 ＝ **70%**。一般形式是 `1 − C(n−c,k)/C(n,k)`，其中 C 表示组合数，且 n ≥ k。官方实现先按题计算，再跨题平均。70% 衡量两份候选中出现可用解的机会；如果部署时还要模型自行挑选一份，选择动作也需要另行评估。[OpenAI，pass@k 估计器](https://github.com/openai/human-eval/blob/master/human_eval/evaluation.py)

### LiveCodeBench · 竞赛编程与标准输入输出 {#livecodebench}

#### 完整实例 · Short Sort {#instance-short-sort}

**来源**　LiveCodeBench Code Generation，v5 中的 `1873_A`，对应 Codeforces 1873A。[LiveCodeBench v5 收录记录](https://github.com/LiveCodeBench/livecodebench.github.io/blob/main/build/v5.json) · [Codeforces 原题](https://codeforces.com/problemset/problem/1873/A)

> **给模型的完整题面（中文转述）**　三张牌的字母分别是 a、b、c。给定它们当前从左到右的排列，可以不操作，也可以任选两个位置交换一次。判断能否得到 abc，提交从标准输入读取数据的完整程序。

**输入输出约定**　首行整数 t 满足 1 ≤ t ≤ 6，随后 t 行各给一个长度为 3 的串，a、b、c 各出现一次。按输入顺序为每组单独输出 YES 或 NO，题面允许大小写混用。原赛题时限 1 秒，内存限制 256 MB。

**原题公开输入**

```text
6
abc
acb
bac
bca
cab
cba
```

<details markdown="1">
<summary>查看完整程序、预期输出和失败示例</summary>

**示例提交**

```python
for _ in range(int(input())):
    cards = input().strip()
    misplaced = sum(card != target for card, target in zip(cards, "abc"))
    print("YES" if misplaced <= 2 else "NO")
```

**逐行预期输出**

```text
YES
YES
YES
NO
NO
YES
```

**判分**　例如 `acb` 交换最后两张即可还原。三个位置全错的 `bca` 是一个三循环，一次交换最多纠正两个位置。`abc` 已经就位，零次交换也符合题意。如果把判断写成 `misplaced == 2`，第一行就会误报 NO。正确程序在这组公开输入上六行全对，错误程序五行正确；后者整份提交仍失败。一组输入含六个排列，统计 pass@1 时它们属于同一道编程题。

</details>

这个基准按竞赛收题。比较成绩时要同时写出子任务（这里是 Code Generation）、release 或题目日期范围、采样次数。若要研究训练截止日期之后的新题，可以按发布日期筛选，并记录确切窗口；仅凭 benchmark 名字无法确定两次运行用了相同的题。[LiveCodeBench 项目与评测场景](https://livecodebench.github.io/)

## Agent · 环境交互与任务完成率 {#agent}

一次交互评测要对齐三个环节：模型每步能看到什么、工具允许它做什么、终止时评测器从哪里取证。网页版可以检查页面内容，代码仓库可以运行回归测试，最终都汇总为任务级结果。

### WebArena · 网页查询与状态核验 {#webarena}

WebArena 把任务放进可重置的网站环境。每一步，模型根据目标及当前页面生成动作，浏览器执行后返回新页面，模型据此继续或停止。下列动作路线是根据任务撰写的示范，验收字段来自官方任务配置。[Zhou 等，WebArena 论文 v4](https://arxiv.org/abs/2307.13854v4) · [WebArena 任务 0 与 565](https://github.com/web-arena-x/webarena/blob/main/config_files/test.raw.json)

#### 完整实例 · 查询 2022 年最畅销商品 {#instance-webarena}

**来源与起点**　WebArena 原始测试集 `task_id=0`，站点为 `shopping_admin`。框架恢复已登录的商店后台会话，把起始页面作为第一条观察交给模型。[官方实例配置，第 0 条](https://github.com/web-arena-x/webarena/blob/main/config_files/test.raw.json)

> **给模型的完整任务（中文转述）**　查出 2022 年销量排名第一的商品。请给出商品名称。

模型可以操作浏览器。试想最终一步应该提交什么：一句“已查到”、一个销量数字，还是商品全名？

<details markdown="1">
<summary>查看从页面观察到停止动作的示范，以及官方验收条件</summary>

下表演示一种求解路线。中间操作按语义转述，商品名和验收字段取自官方配置；未执行浏览器轨迹回放。

| 步骤 | 当前可用信息 | 模型动作及其目的 |
| --- | --- | --- |
| 1 | 已登录商店管理后台，任务指定年份和排名 | 打开畅销商品报表，取得按销量统计的页面 |
| 2 | 可设置统计范围 | 选择 2022 年 1 月 1 日至 12 月 31 日并生成报表，使结果与题意对齐 |
| 3 | 报表给出该时间范围内的商品销量 | 读取销量最高一行的完整商品名，保留名称中的 ™ |
| 4 | 已得到目标字段 | 提交停止动作 `stop [Quest Lumaflex™ Band]` |

**验收**　此实例配置了 `string_match`，其 `exact_match` 参考值为 `Quest Lumaflex™ Band`。评测器读取停止动作里的回答，清理首尾空白等格式并统一小写后比较。上面的回答得 **1**；若提交 `stop [Quest Lumaflex Band]`，会因缺少 ™ 得 **0**。走到正确页面却只回答“已查到”，也得 **0**。[WebArena 字符串判分器](https://github.com/web-arena-x/webarena/blob/main/evaluation_harness/evaluators.py)

</details>

**换一种验收条件。** 同一套 WebArena 的任务 565 要求在 GitLab 创建 TODO 仓库，并把 DIY 论坛最活跃的十条创意链接写入 README。评测器使用 `program_html` 读取该仓库的 `main/README.md`，核对十条必需链接。即使最终回复列全了链接，README 为空仍会失败。

任务 0 的证据是最终回答，任务 565 的证据是仓库状态。两者都以整道任务为单位统计成功率。

### SWE-bench Verified · 仓库修复与回归测试 {#swebench}

真实实例 `astropy__astropy-12907` 对应 Astropy issue #12906，起始提交为 `d16bfe05a744909de4b27f5875fe0d4ed41ce607`。用户报告的是模型组合问题：两个独立的一维线性变换各依赖一个输入，将它们先组合起来，再与一个坐标投影并列，程序就误判了依赖关系。把依赖记作 1、独立记作 0，可以只看输出矩阵的右下角。[Astropy 原始 issue 与矩阵输出](https://github.com/astropy/astropy/issues/12906) · [SWE-bench Verified 测试集，首条记录](https://huggingface.co/datasets/SWE-bench/SWE-bench_Verified/viewer/default/test?row=0)

| 比较对象 | 右下角两行 | 意义 |
| --- | --- | --- |
| 两个线性变换的正确依赖 | `1 0` / `0 1` | 两个输出各自只依赖一个输入 |
| 出错的嵌套组合 | `1 1` / `1 1` | 两个输出都被标成依赖两个输入 |

在一个允许使用终端的 agent 配置中，模型可以根据 issue 复现两种组合、检查矩阵拼接函数、修改实现，然后提交 diff。官方参考修复保留了右侧子模型已有的依赖矩阵。评测时只向求解端提供约定的题面与仓库，参考补丁和验收测试留给判分端；提交的补丁可以有自己的实现。[Astropy 参考修复 PR #12907](https://github.com/astropy/astropy/pull/12907)

官方 harness 在指定环境应用候选补丁、运行测试、解析日志。该实例的 **FAIL_TO_PASS** 指定了两个原先失败的参数化用例（编号 6 和 9），修复后都应通过。**PASS_TO_PASS** 覆盖原先正常的行为，包括对矩阵拼接函数的检查。若新用例通过、已有矩阵运算却发生回归，这个 issue 仍不能计入 resolved。整个集合的 resolved % 是已解决实例数占评测实例数的比例。[SWE-bench 数据与运行入口](https://github.com/SWE-bench/SWE-bench) · [补丁判分实现](https://github.com/SWE-bench/SWE-bench/blob/main/swebench/harness/grading.py)

## 对照两份成绩时，先核对分母和预算 {#reporting}

假设一份报告写“模型 A 的 HumanEval 为 70%”，另一份写“模型 B 为 60%”。如果前者是 pass@2、后者是 pass@1，连每题允许的候选数量都不同。对 agent，还要多问一句：**一次尝试里，模型有几次机会看到错误并修正？** 在同一次轨迹中跑十次测试，与从相同初始状态独立尝试十次，是两种不同的预算。

| 比较前要对齐的项目 | 至少记下什么 |
| --- | --- |
| 所有评测 | checkpoint 标识及 base/instruct 状态、题集版本与 split、实际题数、评测器版本、聚合分母 |
| General | 提示模板及示例数、比较候选概率或生成答案、提取器及无效输出如何计分 |
| Coding | 语言与执行环境、采样温度、每题生成份数 n、报告的 k、超时与测试范围 |
| Agent | 框架和工具、初始环境、每次尝试的步数与 token 上限、独立重试数、失败与基础设施错误数 |

从单题回看全表，MMLU 问的是模型在候选中选中了谁，GSM8K 问的是它交出的答案能否被提取，代码基准检查程序在测试中的行为，交互任务还要说明模型能取得哪些观察、能改变哪些状态。**单题保留输入和判分证据，整套保留分母和预算**，一个百分数才足以让另一个人理解并复核这次比较。
