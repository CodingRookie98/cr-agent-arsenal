# 宿主执行后端适配与垂直切片编排 (Host Adapters & Orchestration)

本规程定义后端无关的自动选型策略、垂直切片交接契约与自治编排纪律，不绑定单一厂商工具或具体模型名。

## 1. 自动后端选型与能力矩阵 (Auto-Selection)

`Execute` 开工前**默认自动选型，不弹强制后端问卷**；仅当首选后端不可用、鉴权失效或存在明显歧义时才询问用户：

| 后端形态 | 默认触发策略 | 上下文隔离 | 并行能力 | 适用场景 |
|---|---|:---:|:---:|---|
| **宿主原生子智能体** | **默认首选**（宿主具备派发原语时） | 强（独立会话/工作区） | 支持无冲突并行 | 垂直切片实现、只读探查、**独立对抗审查（必选隔离）** |
| **当前会话内联** | 小规模紧耦合循环，或宿主无子智能体原语时自动回退 | 无 | 串行 | 单切片快速闭环、满足 §3.2 止损准则后的前台直写（**严禁用于独立审查**） |
| **外部无头 CLI** | 仅在用户显式指定或需跨进程隔离时启用（如 `<agent-cli> -p`） | 强（独立进程） | 支持后台批次 | 外部沙箱执行；模型沿用 CLI 自身配置，严禁硬编码品牌/版本号 |

> 会话内进度视图对接宿主原生步骤清单原语（如 `update_steps`）；跨会话唯一真相源始终是计划文件头部 `Active Checkpoint`。

---

## 2. 垂直切片交接规约 (Vertical Slice Handoff)

派发子智能体执行垂直切片时，按**零共享会话上下文的独立 Payload** 构造，只传**精炼自包含的五要素**——**不要预粘贴大段结构体或源码全文**，明确引导子智能体使用**并行只读/检索工具**直接核验仓库最新上下文：

1. **目标与完成判据（Goal & Done）**：切片要交付的端到端可观察行为及边界；
2. **契约不变量（Contract Invariants）**：不可破坏的对外签名、数据约束、兼容性底线与非目标项；
3. **相关模块指针（Module Pointers）**：入口源码、契约定义与测试路径指针（大任务可选 `scripts/pack-handoff.py brief` 打包传路径）；
4. **精确验收命令（Verification Command）**：子智能体在末次编辑后必须新鲜重跑至 Exit Code 0 的 L0/L1 命令（任何改动都会使先前的通过记录失效）；
5. **作用域护栏与遇阻边界（Scope & Obstacle Guardrails）**：允许改动的文件边界；**方法遇阻时可在边界内换实现路径，严禁未经主调度同意擅自降级或替换原定交付结果**；局部障碍不影响其余无依赖子项时，完成其余部分并如实回传未完成项及原因；严禁改写计划复选框、严禁私自再派审查员、严禁破坏性 Git 与运行时向人类提问（未决决策须在派发前给出或转为显式默认假设）。

**标准派发提示词骨架**（按需裁剪，保持自包含）：

````markdown
You are an isolated execution subagent (no parent chat history). Complete the vertical slice below strictly within scope.
- **Goal & Done**: [端到端行为与完成判据]
- **Contract Invariants**: [不可破坏的签名/约束/非目标]
- **Module Pointers**: [入口、契约、测试路径；用并行只读工具直接核验最新源码]
- **Verification**: `[必须实跑至 Exit Code 0 的精确命令]` (re-run fresh after your final edit and check full output; prior green runs are invalidated by any edit)
- **Guardrails**: Only edit `[允许路径]` (plus optional long-log output at `.goal-loop/logs/<task-id>.log`). If your chosen method hits a blocker, try another approach within scope — NEVER silently downgrade or substitute the requested outcome. If blocked on part of the slice, finish independent parts and report `partial` with blockers. Do not edit plan checkboxes, run destructive git, spawn reviewers, or ask the user mid-run (return `partial`/`blocked` to the orchestrator instead).
- **Return Contract**: Output ONLY the compressed 4-field summary (`status`, `changed_files`, `tests_run`, `risks`); omit raw trial logs (if needed, write long logs to `.goal-loop/logs/<task-id>.log` and pass the path).
````

**结构化回传契约**（缺任一关键事实视为未完成；仅回传主调度决策所需事实，丢弃中间试错噪音与原始长日志）：
- `status`: `done | partial | blocked`（`partial` 须列明已完成项与受阻未完成项；`blocked`/`partial` 附 [failure-recovery-protocol.md](failure-recovery-protocol.md) 熔断摘要）
- `changed_files`: 实际增删改相对路径及 `git status --short` 实况
- `tests_run`: 真实执行命令、退出码与关键摘要（超长日志按任务隔离落盘至 `.goal-loop/logs/<task-id>.log` 并仅回传路径指针）
- `risks`: 局部可逆裁决、未覆盖边界或遗留风险（无则 `none`）

> **Zero-Trust 验收**：主调度收到回传后，必须亲自核对 `git diff` 并独立重跑验收命令，验真无误后再更新计划复选框与 `Active Checkpoint`。

---

## 3. 降级、假失败与止损 (Degradation & Stop-Loss)

所选后端不可用时，说明原因并切换至可行后端（切换记入 `Active Checkpoint`）；**审查类任务严禁降级为作者内联自审**，无法保证隔离时升级人类裁决。

### 3.1 假失败与延迟落盘判别 (Silent Landing SOP)
外部 CLI 或后台进程返回非零退出码时，文件可能已落盘仅收尾失败。**严禁直接重跑覆盖，必须先验真**：
1. 执行 `git status -s` 核对目标文件（高 I/O 环境首发为空则复查一次），仅清理本次误产的未跟踪临时文档；
2. 直接运行该切片对应的编译或单测验收命令；
3. **三态裁决**：产物完整且测试全绿 → 判为 **Silent Landing** 直接验收；代码通过编译仅缺测试 → 保留代码补齐测试；产物残缺或编译破坏 → 判真故障，按 [failure-recovery-protocol.md](failure-recovery-protocol.md) 止血或切后端。

### 3.2 切回前台直写的四条止损准则 (Direct-Write Criteria)
仅适用于 `Execute` 非审查子任务，以下 **4 条同时满足**时告知用户切回当前会话直写：
1. **高重写率**：连续 ≥2 批中 >50% 后台产出需整体重写；
2. **系统性错配**：同类结构错误（编造字段、放宽类型）跨文件反复出现；
3. **前台掌握全量上下文**：主调度已读完目标契约与夹具，掌握事实显著多于后台；
4. **剩余高度同质化**：完成首个样本后其余为机械复刻。

---

## 4. 并行编排与超期收口 (Parallelism & Waiting)

- **无独立派发账本**：不建独立账本文件；仅在异步派发时，于计划 `Active Checkpoint` 记录一行在途任务与基线摘要。
- **并行纪律**：同文件写入**严禁并行**（合并串行）；无文件冲突的独立写切片或只读探查可批内并行（默认在途 ≤3）；全局构建与级联审查（R1 → R2）严禁并行。
- **超期与重派上限**：单次等待预算为 **1 个检查点周期**；主动探测连续 2 次无新输出或句柄失效即判超期，按「中断句柄 → 记录原因 → 收窄重派或切换隔离后端」串行收口。同角色同基线重派上限 **2 次**，触顶按 [failure-recovery-protocol.md](failure-recovery-protocol.md) 升级人类裁决。

---

## 5. 自治编排纪律 (Orchestration Discipline)

1. **先裁决，不卡死（Rulings, not stalls）**：`Execute` 遇非致命歧义或计划微瑕疵时，主调度直接做最小可逆裁决并在计划 Context Log 写入 `Ruling: <决策与依据>` 推进；仅触及 **4 类硬停边界** 时停下请示人类：① 公共契约/Schema 破坏性变更；② 不可逆数据销毁、权限越界或安全红线；③ 3-Tries 熔断未收敛；④ 验收口径与既有事实直接冲突。
2. **两档能力路由（厂商中立）**：**`高推理档`** 负责 `Align`、架构设计、复杂排障与独立对抗审查；**`高速执行档`** 负责垂直切片实现、测试编写与机械文档同步。遵循 **「轮次成本优于单价（Turn count beats token price）」**——能用强档 1 轮收口时，勿用弱档反复返工。
3. **同形合批 + 禁套娃 + 指针交接**：跨文件无冲突的同形微改合批为单次派发；执行子智能体严禁私自再派审查员；大上下文交接可选 `scripts/pack-handoff.py`（输出至 `.goal-loop/`）仅传文件路径指针。
