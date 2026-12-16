# 高自治 V4.0 重构实施计划：公共技能、协作规范与治理文档同步

> **文档控制信息**
> - **文档标识**: PLAN-HIGH-AGENCY-SKILLS-V4-2026
> - **当前版本**: V1.0.0
> - **文档状态**: Active
> - **生效日期**: 2026-12-16
> - **执行通道**: **Heavy Track（跨技能契约演进与高自治架构重构）** —— 独立功能分支 + 垂直切片实施 + 独立自适应隔离对抗审查
> - **状态**: 已完成
> - **分支**: `refactor/high-agency-skills-v4`
> - **核心架构裁决**: [ADR-0006 面向高能力模型的公共技能与协作规范高自治重构](../../explanation/decisions/0006-high-agency-skills-v4.md)

---

### Active Checkpoint

- **当前阶段**: `DONE`（全量门禁与独立 V4.0 自适应隔离对抗审查均已通过）
- **状态**: 已完成
- **已完成**:
  - **S1（`dual-round-review` V4.0）**：升级为自适应隔离对抗审查（默认独立自证 R1 + 条件 R2）、Causal Scope 因果归属边界，退役 ~2,900 行正则/SHA256 脚本、模板与旧测试并新建 `test_v4_surface_contract.py`；
  - **S2（`goal-loop` V4.0）**：抬升 Heavy Path 门槛、收敛 6 条工程不变量、自动选型宿主后端取消开工问卷、回归单计划真相源并退役 `optional-skill-dependencies.md` 与 `atomic-task-template.md`；
  - **S3（外围技能高自治校准）**：落地 `frontend-qa-gate` V2.1（Smoke 默认 vs Full）、`taste-driven-designer` V2.1（Quick Polish 默认 + 可选种子脚本）、`doc-governance` V3.1（三大务实支柱 + Diátaxis 尺度边界）；
  - **S4（规范、ADR-0006、RFC/ADR 流转与文档同步）**：同步 `contexts/AGENTS.md`（98 行）与根 `AGENTS.md`（35 行），创建 `ADR-0006` 与本计划，流转 `RFC-0001`/`RFC-0002` 及 `ADR-0001`/`ADR-0002` 为 `Superseded`，修复历史断链，升级 5 份技能架构设计书及 `GOVERNANCE.md` / `docs/index.md` / `README.md` / `changelog.md`；
  - **Verify（独立对抗终审）**：实战启用 V4.0 独立只读 R1 红队检出并修复 `R1-1`（P1：补齐 `ADR-0006` ↔ `ADR-0001`/`0002` MADR 3.0 双向 `Supersedes` 链）与 `R1-2`（P2：`documentation-sync-matrix.md` 对齐按需审查摘要），经独立 Scoped Delta R1 复核取得 **`Verdict: PASS`（Zero Blockers）**。
- **待办**:
  - 等待人类确认合并至 `master` 及按需运行 `contexts/install.py` 同步本机全局提示词。

---

## 1. 目标与范围 (Goal & Scope)

面向具备强推理、原生并行工具调用、1M 上下文与 Orchestrator–Worker 分层能力的新一代主力模型（详见 [ADR-0006](../../explanation/decisions/0006-high-agency-skills-v4.md)），破除早期弱模型防御性脚手架形成的「拐杖变牢笼（Crutch → Cage）」与过度服从税，对本仓库公共技能体系与协作规范执行 V4.0 高自治升级，同时保持公共技能严格厂商中立、保留核心安全与隔离防线。

---

## 2. 垂直切片任务清单 (Vertical Slices S1–S4)

| 切片 | 职责范围 | 核心交付项 | 状态 |
| :---: | :--- | :--- | :---: |
| **S1** | `skills/dual-round-review/` | V4.0 自适应隔离对抗审查（Adaptive R1 → 条件 R2、Causal Scope、轻量交付），退役 ~2,900 行正则/SHA256 脚本、模板与旧测试，建立 `test_v4_surface_contract.py` | ✅ 已实现 |
| **S2** | `skills/goal-loop/` | V4.0 高自治收敛循环（抬升 Heavy 门槛、6 条工程不变量、垂直切片、自动宿主后端、单计划真相源），退役 `optional-skill-dependencies.md` 与 `atomic-task-template.md` | ✅ 已实现 |
| **S3** | `skills/frontend-qa-gate/` · `skills/taste-driven-designer/` · `skills/doc-governance/` | `frontend-qa-gate` V2.1（Smoke 默认 / Full）；`taste-driven-designer` V2.1（Quick Polish 默认 / Art Direction + 可选种子）；`doc-governance` V3.1（三大务实支柱与 Diátaxis 尺度边界） | ✅ 已实现 |
| **S4** | `contexts/AGENTS.md` · `AGENTS.md` · `README.md` · `docs/` | 更新两级 `AGENTS.md`；创建 `ADR-0006` 与本计划；`RFC-0001`/`RFC-0002` 原位流转 `Superseded`；修复 4 处断链；升级 5 份架构设计书；同步 `GOVERNANCE.md`、`docs/index.md`、`README.md` 与 `changelog.md` | ✅ 已实现 |

---

## 3. 验收标准与硬门禁 (Acceptance Criteria)

1. `python3 scripts/doc-gates/check-all.py --full` → `Exit Code 0`（物理断链 0、健康体检 0 阻断、可回答性 0 FAIL、全仓 `skills/` 与 `scripts/` pytest 全绿）；
2. `python3 -m pytest contexts/ -q` → `Exit Code 0`（三层上下文组装与平台约束测试全绿）；
3. `contexts/AGENTS.md` 总行数 `≤ 98` 行，仓库根 `AGENTS.md` 总行数 `≤ 60` 行，`docs/AGENTS.md` 总行数 `≤ 30` 行；
4. `skills/_shared/tests/test_skill_surface_sentinels.py`（C-01 / C-05+YAML / C-07 四注册面与 6 个现役技能双向对齐）全绿；
5. 由与编码者隔离的独立子智能体完成终审并取得 Zero Blockers 裁决后，方可收口状态为 `已完成` 并合并至 `master`。
