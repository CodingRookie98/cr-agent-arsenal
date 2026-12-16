---
name: goal-loop
description: Use for cross-session or multi-stage engineering goals, public contract/architecture changes, high-uncertainty features, or brownfield bug fixes needing reproduction and regression. Runs a 5-stage loop (Align, Plan, Execute, Verify, Close) with 3 tracks, tiered testing (L0-L3), 3-Tries circuit breaking, and adaptive isolated review.
license: MIT
---

# `goal-loop` 目标收敛循环 (V4.0)

面向跨会话、高不确定、契约演进与存量排障任务的高自主收敛循环：以**计划文件 + 头部 `Active Checkpoint` 为唯一跨会话真相源**，通过 **`Align → Plan → Execute → Verify → Close`** 五阶段与三轨分流，以验证优先、3-Tries 非阻塞熔断与隔离对抗审查守住交付质量。

本文件为**路由层**，阶段细则与编排契约下沉在 `references/` 按需读取。

## 何时使用 / 何时不用

- **使用**（满足任一）：跨会话或多阶段研发目标；改动公共契约、持久化 Schema 或核心架构；高不确定性新特性或需技术选型；存量缺陷修复（需先复现 + 最小修复 + 回归测试 + Diff 边界审查）。
- **不用**：目标清晰、范围可控的常规单文件或同形多文件编辑（不因涉及 2–5 个文件机械触发）、纯文案/配置微调、只读问答检索。

## 核心不变量 (6 Engineering Invariants)

1. **单计划唯一真相源**：计划文件与头部 `Active Checkpoint` 是唯一跨会话真相源，不建并行派发账本或冗余状态文件；进入新阶段或恢复会话先读 `Active Checkpoint`。
2. **先对齐再大动（Heavy Track）**：重大架构、公共契约或高不确定性任务，取得 User Nod 与选型共识后再进入 `Plan` 与编码。
3. **分支隔离与安全 Git**：在独立功能/修复分支作业，不直接在主干分支改写；严禁破坏性重写历史命令（`reset`/`rebase`/`revert`/`restore`/`clean -fd`/`push -f`/`branch -D`）。
4. **验证优先与按风险分层测试（L0–L3）**：`Maintenance-Patch` 与纯逻辑严格先复现 Red 后修复 Green；架构探索、UI 与重构允许按垂直切片行为验证；裁定测试 Exit Code 0 方可原子提交。
5. **3-Tries 非阻塞熔断**：同一错误连续 3 次未收敛（场景子上限优先）即停机调研或标记 `parked` 升级，独立子任务继续推进；`Verify` Delta Re-Loop 上限 5 次。
6. **高危改动独立隔离审查**：联动 `dual-round-review`（V4.0 自适应隔离对抗审查），高危或争议阻断项清零后放行合并。

## 五阶段与三轨路由

| 阶段 | 目标 | 联动技能（可选） | 产物 / 指针 |
|:---:|---|---|---|
| **Align** | 意图对齐、假设压力测试与技术选型 | `clarification-protocol` | User Nod；RFC `docs/proposals/RFC-*.md`；调研 `docs/explanation/analysis/` |
| **Plan** | 实施计划、L0–L3 测试定级与垂直切片 DAG | — | [goal-plan-template.md](templates/goal-plan-template.md) + [testing-decision-matrix.md](references/testing-decision-matrix.md) |
| **Execute** | 隔离分支垂直切片实现、验证与原子提交 | — | [host-adapters.md](references/host-adapters.md) |
| **Verify** | L2/L3 集成构建、前端条件验收与隔离对抗审查 | `taste-driven-designer`、`frontend-qa-gate`、`dual-round-review` | [stage-progression-protocol.md](references/stage-progression-protocol.md) |
| **Close** | 文档联动同步与计划归档 | `doc-governance` | [documentation-sync-matrix.md](references/documentation-sync-matrix.md) |

- **Heavy Track**：全量五阶段；适用于跨会话复杂目标、公共契约/架构变更或高不确定性任务。
- **Fast-Track**：豁免 `Align`，直入轻量 `Plan → Execute → Verify → Close`；适用于边界清晰、契约不变的常规多文件任务。
- **Maintenance-Patch**：豁免 `Align` 与重型拆解，强制保留 3-Tries 熔断、先复现后修复、同提交回归测试与 Diff 边界锁；一旦需改公共契约立即升级 Heavy Track。
- **执行自治与两档路由**：`Execute` 自动采用宿主最优隔离后端（子智能体 / 内联回退），开工前不弹强制问卷；按能力分层路由——`高推理档` 负责 `Align`、架构、复杂排障与独立审查，`高速执行档` 负责垂直切片实现与测试；探索与校验优先**并行批处理只读工具**压缩轮次。

## 交接脚本（可选）

派发大上下文子切片或终审前，可用 `scripts/pack-handoff.py` 生成独立文件指针交接包：

```bash
SKILL_DIR="<goal-loop 技能实际所在目录>"
python3 "$SKILL_DIR/scripts/pack-handoff.py" brief <plan_file> --task <task_id> [--out <path>]
python3 "$SKILL_DIR/scripts/pack-handoff.py" review-pkg <base_ref> [head_ref] [--repo <dir>] [--out <path>]
```

## 参考导航

- [stage-progression-protocol.md](references/stage-progression-protocol.md) — 三轨判定矩阵、五阶段执行细则与门禁
- [testing-decision-matrix.md](references/testing-decision-matrix.md) — 改动特征到 L0–L3 测试定级与防逃逸规则
- [host-adapters.md](references/host-adapters.md) — 自动后端选型、垂直切片交接规约与编排自治纪律
- [failure-recovery-protocol.md](references/failure-recovery-protocol.md) — 3-Tries 熔断、场景子上限与非阻塞升级
- [context-engineering.md](references/context-engineering.md) — 单计划真相源、事件驱动落盘与断点恢复
- [documentation-sync-matrix.md](references/documentation-sync-matrix.md) — `Close` 阶段 Diátaxis 文档联动复核清单
- [goal-plan-template.md](templates/goal-plan-template.md) — 实施方案计划模板
