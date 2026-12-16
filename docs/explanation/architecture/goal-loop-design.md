# `goal-loop` 目标收敛循环技能架构设计书 (Architecture & Design Specification)

> **文档控制信息**
> - **文档标识**: SKILL-DES-GOAL-LOOP-2026
> - **当前版本**: V4.0.0 (高自治 V4.0 升级：抬升 Heavy 触发门槛、收敛为 6 条工程不变量、垂直切片交付、自动选择宿主后端取消开工问卷、单计划唯一真相源去冗余账本与模板)
> - **文档状态**: Active
> - **设计所有者**: 王辉
> - **设计架构师**: Antigravity AI Agent
> - **创建日期**: 2026-09-08
> - **生效日期**: 2026-12-16
> - **参考基准**:
>   - [skills/goal-loop/SKILL.md](../../../skills/goal-loop/SKILL.md) —— 60 行路由层唯一入口（五阶段、三轨分流与 6 条工程不变量）
>   - [ADR-0006 高自治 V4.0 架构裁决](../decisions/0006-high-agency-skills-v4.md) —— V4.0 触发门槛校准与自由度重平衡裁决
>   - [高自治 V4.0 实施计划](../../project/plans/2026-12-16-high-agency-skills-v4.md) —— V4.0 重构落地基线
>   - [架构重构评估报告](../analysis/2026-11-23-goal-loop-architecture-evaluation.md) · [同类前沿调研报告](../analysis/2026-11-23-goal-loop-peer-research.md)

---

### 修订历史记录 (Revision History)

| 版本号 | 修订日期 | 修订人 | 审核人 | 修订描述 |
| :--- | :--- | :--- | :--- | :--- |
| **V4.0.0** | 2026-12-16 | AI Agent | 核心架构组 | 高自治 V4.0 升级（[ADR-0006](../decisions/0006-high-agency-skills-v4.md)）：抬升 Heavy Path 门槛（不因 2–5 个清晰文件机械升级）；11 条铁律收敛为 6 条工程不变量；`Execute` 自动选型宿主最优隔离后端取消开工前强制问卷；严格单一计划真相源废除并行派发账本；退役 `optional-skill-dependencies.md` 与 `atomic-task-template.md`；联动 `dual-round-review` V4.0 与两档能力路由 |
| **V3.0.0** | 2026-11-23 | AI Agent | 王辉 | 五主阶段收敛（`Align → Plan → Execute → Verify → Close`）；退役零使用正则状态脚本与两份僵尸模板；引入 `pack-handoff.py` 与四项编排自治纪律 |
| **V2.0.0–V2.1.0** | 2026-09-14 ~ 2026-10-12 | AI Agent | 王辉 | 确立计划文件真相源、宿主三档执行后端与 `Maintenance-Patch` 存量维护通道 |
| **V1.0.0** | 2026-09-08 | AI Agent | 王辉 | 初版：确立长程目标循环状态机、L0–L3 测试分级判定矩阵与独立对抗终审门禁 |

---

## 1. 背景与核心痛点 (Problem Statement)

在 LLM 驱动的长程软件研发（Long-Horizon Tasks）中，无状态单会话面临上下文腐化、需求失准、测试一刀切、作者自审盲区、无限重试死循环与中断失忆六类失效；而另一方面，过度低阈值触发重型状态机、开工前弹问卷与维护并行账本又会让现代高能力模型陷入「过度服从陷阱」与不必要的交互税。

V4.0 在保留核心工程护城河的前提下，将触发门槛与规则密度重新校准至高自治强推理时代。

---

## 2. 第一性原理与六条工程不变量 (6 Engineering Invariants)

V4.0 将旧版繁密的 11 条铁律提纯为 **6 条高杠杆工程不变量**（见 [SKILL.md](../../../skills/goal-loop/SKILL.md)）：

1. **单计划唯一真相源**：计划文件与头部 `Active Checkpoint` 是唯一跨会话真相源，不建并行派发账本（如 `.goal-loop/dispatch-ledger.md`）或冗余状态文件；进入新阶段或恢复会话先读 `Active Checkpoint`；
2. **先对齐再大动（Heavy Track）**：重大架构、公共契约或高不确定性任务，取得 User Nod 与选型共识后再进入 `Plan` 与编码；
3. **分支隔离与安全 Git**：在独立功能/修复分支作业，不直接在主干分支改写；严禁破坏性重写历史命令（`reset`/`rebase`/`revert`/`restore`/`clean -fd`/`push -f`/`branch -D`）；
4. **验证优先与按风险分层测试（L0–L3）**：`Maintenance-Patch` 与纯逻辑严格先复现 Red 后修复 Green；架构探索、UI 与重构允许按垂直切片行为验证；裁定测试 Exit Code 0 方可原子提交；
5. **3-Tries 非阻塞熔断**：同一错误连续 3 次未收敛（场景子上限优先）即停机调研或标记 `parked` 升级，独立子任务继续推进；`Verify` Delta Re-Loop 上限 5 次；
6. **高危改动独立隔离审查**：联动 `dual-round-review`（V4.0 自适应隔离对抗审查），高危或争议阻断项清零后放行合并。

---

## 3. 触发门槛与五阶段三轨状态机 (Threshold & 5-Stage State Machine)

### 3.1 抬升后的触发边界

* **触发（满足任一）**：跨会话或多阶段研发目标；改动公共契约、持久化 Schema 或核心架构；高不确定性新特性或需技术选型；需先复现、最小修复并补回归测试的存量缺陷；
* **不触发**：目标清晰、范围可控的常规单文件或同形多文件编辑（**不再因涉及 2–5 个文件机械升级**）、纯文案/配置微调、只读问答检索。

### 3.2 五主阶段与三轨裁剪

```mermaid
graph TD
    Start(["目标输入 Goal Input"]) --> Triage{"三轨通道判定<br/>生命周期与契约影响优先"}

    Triage -->|"Heavy Track<br/>跨会话 / 公共契约 / 核心架构 / 高不确定"| Align["Align<br/>意图对齐 User Nod + clarification-protocol + 选型"]
    Triage -->|"Fast-Track<br/>边界清晰、契约不变的常规多文件任务"| Plan
    Triage -->|"Maintenance-Patch<br/>存量契约不变缺陷"| Plan

    Align --> Plan["Plan<br/>单计划模板 + L0-L3 测试裁定 + 垂直切片 DAG"]
    Plan --> Execute["Execute<br/>自动最优隔离后端 + 独立分支 + 垂直切片验证与原子提交"]

    Execute --> FailCheck{"裁定测试与静态门禁 Exit 0?"}
    FailCheck -->|"否"| RetryCheck{"触及 3-Tries 或场景子上限?"}
    RetryCheck -->|"未触顶"| Execute
    RetryCheck -->|"触顶熔断"| Escalate["STOP/RECORD/RESEARCH/ESCALATE<br/>受阻项 parked + 独立切片继续推进"]
    FailCheck -->|"全部切片完成"| Verify["Verify<br/>L2/L3 集成构建 + 前端条件验收 + 自适应隔离对抗审查"]

    Verify --> Gate{"Zero Blockers 且前端 PASS?"}
    Gate -->|"Blockers > 0 (Delta <= 5)"| Execute
    Gate -->|"触及 5 次上限"| Escalate
    Gate -->|"通过并合并分支"| Close["Close<br/>Diataxis 文档联动同步 + 计划归档"]
    Close --> Done(["DONE 目标闭环交付"])
```

---

## 4. 自适应分级测试体系 (Change-to-Test Decision Framework)

核心规程见 [testing-decision-matrix.md](../../../skills/goal-loop/references/testing-decision-matrix.md)：

| 级别 | 测试类型 | 运行阶段 | 核心关注点 | 典型命令 |
|:---:|---|:---:|---|---|
| **L0** | 静态门禁 | `Execute` 每次变更 | 语法、类型安全、Lint、死代码清理 | `tsc --noEmit`, `eslint`, `mypy`, `cargo check` |
| **L1** | 单元测试 | `Execute` 验证循环 | 纯逻辑、边界分支、状态流转 | `pytest`, `vitest run`, `go test` |
| **L2** | 集成测试 | `Verify` 集成验证 | 跨模块契约、存储/I/O 装配、全局构建 | 集成测试套件 + 全局编译构建 |
| **L3** | 端到端测试 | `Verify` 终审前置 | 用户主干链路、CLI 全流程真实产物 | `playwright test`, 端到端验收脚本 |
| **L-Doc** | 文档门禁 | `Close` 归档阶段 | 断链、健康度、契约同步与格式规范 | `check-all.py`, link-checker |

`Plan` 阶段执行影响面分析、I/O 边界穿透（禁止以单测 Mock 逃逸 L2）与用户感知性检查，将测试裁定固化入计划文档。

---

## 5. 执行自治、两档路由与可选外部联动 (Execution Autonomy & Ecosystem)

### 5.1 高自治编排纪律（落地于 `host-adapters.md`）

1. **自动选择最优后端（零开工问卷）**：`Execute` 根据当前宿主能力自动采用隔离工作区子智能体（并行处理无冲突垂直切片）或内联顺序执行回退，取消开工前强制弹窗/问卷确认；
2. **两档能力路由（厂商中立）**：`高推理档` 负责 `Align`、架构规划、复杂排障与独立对抗审查；`高速执行档` 负责边界清晰的垂直切片实现、单测与机械同步；
3. **并行只读批处理**：探索代码、核验依赖与多路校验优先在单回合内并行调用只读工具，压缩往返轮次；
4. **先裁决，不卡死（Rulings, not stalls）**：执行期遇非致命小歧义做最小可逆裁决并记录入计划，仅触及公共契约破坏、不可逆数据风险、3-Tries 未收敛或验收口径冲突时停机请示人类；
5. **可选文件指针交接（`scripts/pack-handoff.py`）**：大上下文子切片或终审前按需调用 `brief` / `review-pkg` 传递文件路径指针，防止主上下文膨胀。

### 5.2 弱耦合可选技能联动

所有外部技能均为按需可选联动（原独立的 `optional-skill-dependencies.md` 冗余手册已于 V4.0 退役，核心静默降级原则直接内化至阶段规程）：

| 主阶段 | 可选联动技能 | 核心门禁与产物 |
|:---:|---|---|
| **Align** | `clarification-protocol` | User Nod；RFC `docs/proposals/RFC-*.md`；选型分析 `docs/explanation/analysis/` |
| **Plan** | — | [goal-plan-template.md](../../../skills/goal-loop/templates/goal-plan-template.md) + L0–L3 测试裁定 + 垂直切片 DAG |
| **Execute** | 宿主自动后端（[host-adapters.md](../../../skills/goal-loop/references/host-adapters.md)） | 隔离分支垂直切片实现、验证与原子提交 |
| **Verify** | `taste-driven-designer`、`frontend-qa-gate`、`dual-round-review` | L2/L3 集成构建；前端产物先过 `frontend-qa-gate`；自适应隔离对抗审查 Zero Blockers（Delta ≤ 5） |
| **Close** | `doc-governance` | 对照 [documentation-sync-matrix.md](../../../skills/goal-loop/references/documentation-sync-matrix.md) 同步文档与归档计划 |

---

## 6. 上下文工程与异常熔断 (Context & Failure Recovery)

* **单计划事件驱动持久化**（[context-engineering.md](../../../skills/goal-loop/references/context-engineering.md)）：仅维护单份计划文档及其头部 `Active Checkpoint`，在阶段切换、关键根因确立、大块探索收敛或上下文压缩前刷新；不再维护独立的 `dispatch-ledger.md`；超长原始日志可按需临时卸载；中断重启通过读 `Active Checkpoint` + `git status -s`（Silent Landing 核验）秒级恢复；
* **确定性 3-Tries 熔断与非阻塞升级**（[failure-recovery-protocol.md](../../../skills/goal-loop/references/failure-recovery-protocol.md)）：同一错误连续 3 次未收敛（场景子上限优先）即执行 `STOP → RECORD → RESEARCH → ESCALATE`，受阻项标 `parked`、下游标 `blocked-by`，独立切片继续推进，待人类裁决后重开；
* **审查隔离不可降级**：审查子智能体异常严禁退化为主会话作者自审，须重试或升级人类。

---

## 7. V4.0 资产拓扑 (Directory Topology)

`skills/goal-loop/` 精简为 **10 个正交文件**（退役 `references/optional-skill-dependencies.md` 与 `templates/atomic-task-template.md`）：

```text
skills/goal-loop/
├── SKILL.md                               # 60 行精炼路由入口（触发门槛、6 条不变量、五阶段三轨）
├── references/
│   ├── stage-progression-protocol.md      # 三轨判定矩阵、五阶段执行细则与门禁
│   ├── testing-decision-matrix.md         # 改动特征 → L0–L3 测试定级与 Mock 防逃逸红线
│   ├── host-adapters.md                   # 自动后端选型、垂直切片交接、两档路由与编排自治纪律
│   ├── failure-recovery-protocol.md       # 3-Tries 熔断、场景子上限与非阻塞升级协议
│   ├── context-engineering.md             # 单计划真相源、事件驱动落盘与断点恢复
│   └── documentation-sync-matrix.md       # Close 阶段 Diátaxis 文档联动复核清单
├── templates/
│   └── goal-plan-template.md              # 通用实施计划模板（Active Checkpoint + 测试裁定 + 垂直切片）
├── scripts/
│   └── pack-handoff.py                    # 可选极薄文件指针交接脚本（brief / review-pkg）
└── tests/
    └── test_goal_loop_contract.py         # pack-handoff.py 行为单测与 V4.0 表面防回流哨兵
```

---

## 8. V3.0.0 → V4.0.0 变更摘要 (Evolution Summary)

| 关注点 | V3.0.0 旧态 | V4.0.0 现役架构 |
| :--- | :--- | :--- |
| **Heavy Path 触发门槛** | 跨越 2 个以上文件/模块或耗时超 10 分钟即升级 | 抬升至**跨会话/公共契约/核心架构/高不确定性**；清晰 2–5 文件改动不机械升级 |
| **核心不变量密度** | 11 条铁律 + 大段细则 | 提纯收敛为 **6 条正交工程不变量**，`SKILL.md` 压缩至 60 行 |
| **后端选择与交互摩擦** | `Execute` 开工前须询问确认执行后端 | **自动采用宿主最优隔离后端**（子智能体 / 内联回退），零前置问卷 |
| **状态文件与模板** | 计划文件 + `.goal-loop/dispatch-ledger.md` + `atomic-task-template.md` + `optional-skill-dependencies.md` | **严格单计划 + `Active Checkpoint` 唯一真相源**，退役派发账本与两份冗余文件 |
| **验证策略与审查联动** | 统一强制先写失败单测 + 固定双轮审查 | 区分纯逻辑/排障先 Red 后 Green 与探索/UI 垂直切片验证；联动 `dual-round-review` V4.0 自适应审查 |
| **能力路由与并发** | 高/中/低三档 + 偏串行检索 | 收敛为**`高推理档` / `高速执行档` 两档路由** + 明确鼓励**并行只读工具批处理** |
