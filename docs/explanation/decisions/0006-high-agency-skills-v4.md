# ADR-0006: 面向高能力模型的公共技能与协作规范高自治重构（V4.0）

> **ADR 控制元数据**
> - **决策编号**: 0006
> - **当前版本**: V1.0.0
> - **当前状态**: Accepted
> - **决策所有者**: 核心架构组
> - **决议日期**: 2026-12-16
> - **取代历史决策 (Supersedes)**: [ADR-0001 交付凭据归档层](./0001-review-evidence-archive-layer.md) · [ADR-0002 子智能体直写通道](./0002-subagent-direct-write-channel.md)
> - **取代历史提案**: [RFC-0001 审查报告持久化归档契约](../../proposals/RFC-0001-review-report-archive.md) · [RFC-0002 子智能体直写契约](../../proposals/RFC-0002-subagent-direct-write.md)
> - **关联实施计划**: [2026-12-16-high-agency-skills-v4.md](../../project/plans/2026-12-16-high-agency-skills-v4.md)

---

## 1. 背景与上下文 (Context and Problem Statement)

本仓库在 Wave 1–3 完成首次架构止血与瘦身之后，仍残留一批诞生于 2024–2025 早期弱推理模型时代的防御性脚手架——核心特征是以繁重的提示词微操、双轮强制串行审查、正则格式门禁与 SHA256 文件转录账本去弥补早期模型容易忘事、易被讨好偏差带偏、不敢自查上下文的弱点。

### 1.1 2025–2026 社区实证共识

近两年的智能体工程实践与学术评测已收敛出四项明确共识：

1. **Harness Bitter Lesson（拐杖变牢笼 / Crutch → Cage）**：针对弱模型时代编织的刚性流程脚本、强制填表与多跳仪式，在模型长程规划与自证能力跃升后会从「提质拐杖」退化为「延迟与摩擦牢笼」，反而削弱模型端到端解决问题的自主性；
2. **Anthropic Degrees of Freedom（自由度校准原则）**：只对不可逆的高风险操作施以窄自由度硬护栏，对架构推理、实现路径与常规探索给予宽自由度，用少量正交的工程不变量替代面面俱到的步骤剧本；
3. **ETH Zurich `AGENTS.md` Too-Obedient Trap（过度服从陷阱）**：实证研究表明，冗余、低阈值触发的规则会让强推理模型机械服从无关仪式，引入 >20% 的推理与工具轮次税，甚至为了满足形式要求而偏离真实工程目标；
4. **Reasoning Rigidity & Constraint Attention Drift（推理僵化与约束注意力漂移）**：提示词规则体量与编号细则越密集，高推理模型越容易把思考预算耗散在格式自检（如精确标题前缀、SHA256 截断、多账本同步）而非第一性原理根因分析上。

### 1.2 目标主力模型能力校准与厂商中立原则

本次 V4.0 架构重构以 2026 年末两类代表性主力模型的能力画像为校准基准：

* **Google Gemini 4（Neon / Hydrogen）**：具备可调思考深度（tunable thinking）与天然的 **Orchestrator–Worker 分层**能力——高推理档擅长架构拆解、深度红队穿透与争议裁决，高速执行档擅长在清晰契约下快速推进垂直切片实现与测试；
* **DeepSeek V4.1 / V4.1-Flash-1214**：具备原生**并行工具调用**、**1M 超长上下文 + 前缀缓存**、可调 `reasoning_effort`、面向真实仓库的 DeepSWE / Terminal-Bench 长程自主排障能力及多模态理解升级。

**为何公共 `skills/` 仍坚持严格厂商中立**：主力模型代际更替极快，在跨仓分发的公共技能中硬编码具体厂商或模型名会立刻引入过时耦合与移植障碍。因此，V4.0 将上述代际能力抽象为**平台与厂商无关的能力原语**——`高推理档` / `高速执行档` 两档路由、单回合并行只读工具批处理、以及面向强自证能力的轻量化工程不变量；具体模型选择权留给宿主配置层。

---

## 2. 考虑的备选方案 (Considered Options)

* **方案 A（选定）：高自治 V4.0 范式升级与历史文书契约正式退役**
  - 彻底拆除 `dual-round-review` 的正则校验、SHA256 哈希核验与强制入库全文归档官僚链（取代 `RFC-0001` 与 `RFC-0002` 对公共技能的约束，同时完整保留历史 `docs/project/reviews/` 作为只读 Write-Once 归档）；升级为「默认独立自证 R1 红队 + 条件触发 R2 元架构师」与「因果归属边界（Causal Scope）」；
  - 重构 `goal-loop` 为高自治 V4.0（抬升 Heavy Path 触发门槛、收敛为 6 条工程不变量、自动选择宿主后端取消开工问卷、回归单计划真相源删除冗余派发账本与两份冗余模板/细则）；
  - 同步轻量化 `frontend-qa-gate` V2.1、`taste-driven-designer` V2.1、`doc-governance` V3.1，并校准 `contexts/AGENTS.md` 与仓库根 `AGENTS.md` 触发阈值与并行批处理习惯。
* **方案 B（未采纳）：保留现有 V3.0 机械归档门禁，仅微调提示词措辞**
  - 仍需维护 ~2,900 行只检验排版与哈希截断的脚本/测试/模板，继续在常规 PR 中强制支付两轮串行审查与写盘转录税，无法根治 Crutch → Cage 与过度服从陷阱。
* **方案 C（未采纳）：完全取消独立审查与长程循环，仅依赖单会话自由发挥**
  - 违背「Reviewer ≠ Author」与「Zero-Trust 验收」核心防线，面对跨会话架构重构、鉴权/并发/数据迁移等高危变更仍存在讨好型盲从与浅层补丁风险。

---

## 3. 最终决策与裁决 (Decision Outcome)

选定 **方案 A**，在全仓公共技能与协作规范落地以下 V4.0 变更与退役裁决：

1. **`dual-round-review` V4.0（自适应隔离对抗审查）**：
   - **退役 ~2,900 行正则/哈希官僚资产**：物理移除 `scripts/check-review-report.py`、`.sh`、`scripts/prepare-review-context.py`、`.sh`、3 份刚性报告/索引模板（`r1-report-code.md`、`r2-report.md`、`review-archive-index.md`）与 3 套旧脚本/表面测试，新建聚焦核心不变量的轻量表面契约测试 `tests/test_v4_surface_contract.py`；
   - **自适应轮次（Adaptive R1 → 条件 R2）**：默认派发独立上下文且具只读并行核验能力的 R1 红队，报 0 个 P0/P1 直接放行免派 R2；仅在 R1 报出争议性 P0/P1 或高危 Full 审查（核心架构、鉴权、交易支付、并发调度、不可逆数据迁移、重大发布门禁）时触发独立 R2 元架构师终审；
   - **因果归属边界（Causal Scope）**：替代机械的「±5–10 行邻近锁」，凡由本次变更直接引入或破坏不变量/契约触发的缺陷（无论失效点是否跨模块）均可定级 P0/P1，无因果关系的既有历史债降级 P2/P3；
   - **轻量交付与 RFC 取代**：审查结论默认直出对话/PR 评论或 `.review-context/`，不再强制入库全文归档与 SHA256 核验；[RFC-0001](../../proposals/RFC-0001-review-report-archive.md) 与 [RFC-0002](../../proposals/RFC-0002-subagent-direct-write.md) 原位流转为 `Superseded`，历史 `docs/project/reviews/` 保持完整只读 Write-Once 归档不受破坏。
2. **`goal-loop` V4.0（高自治五阶段收敛循环）**：
   - **抬升 Heavy Path 门槛**：仅在跨会话/多阶段、公共契约或持久化 Schema/核心架构变更、高不确定性或需复现回归的存量缺陷时触发；目标清晰的常规 2–5 文件修改不机械升级；
   - **收敛为 6 条工程不变量 + 垂直切片**：精简 `SKILL.md` 与 `references/`，推行垂直切片交付与「验证优先」；
   - **消除交互摩擦与并行账本**：`Execute` 自动选用宿主最优隔离后端（取消开工前强制问卷）；坚持单计划文件 + `Active Checkpoint` 唯一真相源（不再维护并行 `dispatch-ledger.md`）；退役冗余的 `references/optional-skill-dependencies.md` 与 `templates/atomic-task-template.md`。
3. **其余公共技能高自治校准（V2.1 / V3.1）**：
   - **`frontend-qa-gate` V2.1**：新增双范围执行——默认 **Smoke**（聚焦 6–8 项核心断言、鼓励并行采集、`--min-assertions=4`），整页/发版前按需升级 **Full**（Tier 1 全量 23 项 + Tier 2 4 项 `pending_human`）；
   - **`taste-driven-designer` V2.1**：新增双模式——默认 **Quick Polish**（直出 1 份高辨识度方案 + 1–2 轮独立盲审 + 10 项 AI Tells 减法），旗舰重塑按需升级 **Art Direction**；`scripts/generate-seed.py` 定位为可选创意破冰脚本而非必跑仪式；
   - **`doc-governance` V3.1**：明确三大务实核心支柱（变更契约同步 / Append-Only MADR / 零断链校验），明确 Diátaxis 四象限为 0-to-1 与大型知识库推荐拓扑，不强迫中小仓库为分类纯洁将 1 页清晰文档硬拆 4 份。
4. **全局与仓级规范校准（`contexts/AGENTS.md` 与根 `AGENTS.md`）**：
   - `contexts/AGENTS.md` 严格守住 **≤ 98 行**防回流上限：同步抬升 Heavy Path 触发门槛、对齐 `dual-round-review` V4.0 自适应隔离审查、并新增**并行工具批处理（Parallel Batching）**指导；
   - 仓库根 `AGENTS.md` 严格守住 **≤ 60 行**：允许主智能体直接完成 1–2 文件的清晰精准微调（避免不必要的子智能体往返延迟），同时维持实质性多模块实现默认委派、Zero-Trust 独立验收与 Reviewer ≠ Author 隔离红线。

### 3.1 积极后果 (Positive Consequences)

* **大幅降低维护债与指令噪音**：`skills/` 净删数千行脆弱的正则解析器、哈希脚本与冗长模板，指令预算更集中于真正决定正确性的工程不变量；
* **显著压缩常规交付延迟**：常规清晰改动留在 Fast Path、无缺陷审查 R1 直通放行、前端常规 PR 走 Smoke 并行采集、设计微调走 Quick Polish，彻底消除「大锤砸核桃」式轮次税；
* **更契合现代强模型工作方式**：释放并行只读工具批处理、长上下文自证与 `高推理档` / `高速执行档` 分层潜力，减少推理僵化；
* **核心防线丝毫不退让**：上下文隔离审查（Reviewer ≠ Author）、Untrusted Data 防注入、空结果优先、Zero-Trust 独立验收、3-Tries 熔断与真实磁盘证据 QA 门禁全部保留。

### 3.2 消极后果与已知代价 (Negative Consequences / Trade-offs)

* **放弃仓库内强制审查全文归档与 SHA256 机械门禁**：若特定合规或审计场景要求在 Git 历史中永久逐字留存每轮审查报告，需由宿仓自身策略按需落盘精简裁决摘要，公共技能不再内建强制归档校验器；
* **抬升自动触发门槛后对主智能体判断力提出更高要求**：区分「清晰常规多文件改动」与「隐含公共契约变更」、以及判断 R1 缺陷是否具争议需升级 R2，依赖模型自身的工程审慎度与 Zero-Trust 纪律；
* **放弃强制双轮后依赖 R1 自证质量**：Adaptive 模式下若 R1 报 0 阻断即直通放行，因此必须保证 R1 在独立隔离上下文、高推理档位下执行，且高危领域仍强制走 Full 双轮。

---

## 4. 修订历史 (Revision History)

| 版本号 | 修订日期 | 修订人 | 修订描述 |
| :--- | :--- | :--- | :--- |
| **V1.0.0** | 2026-12-16 | AI Agent | 正式裁决实施高自治 V4.0 重构，退役 `dual-round-review` 正则/SHA256 归档官僚链并取代 RFC-0001/0002，同步升级全仓公共技能与协作规范 |
