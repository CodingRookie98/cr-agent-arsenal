# [目标名称] 实施方案计划 (Implementation Plan)

> **控制信息**：通道 `[Heavy | Fast-Track | Maintenance-Patch]` | 状态 `[未开始 | 进行中 | 已完成 | 熔断受阻]` | 分支 `feature/goal-[name]` | User Nod `[批准人 / 基线 SHA]` | 调研/RFC `[docs/explanation/analysis/... 或 豁免]`
> **唯一真相源**：本文件与下方 `Active Checkpoint` 是唯一跨会话真相源（不建并行状态文件）；`.goal-loop/` 仅按需用于 `pack-handoff.py` 交接包或超长日志卸载。

---

## 🚀 活跃状态与检查点 (Active Checkpoint)

- **通道 / 阶段**: [Heavy | Fast-Track | Maintenance-Patch] / [Align | Plan | Execute | Verify | Close | DONE]
- **当前任务 / 重试**: [无 | Task E-1]（重试 0/3 · Delta Re-Loop 0/5）
- **最近验证**: [无 | Exit Code 0, X passed]
- **最新提交**: [无 | Commit SHA]
- **在途异步任务**: [无 | 仅异步派发时记一行任务/基线]
- **阻断 / 备注**: [无 | parked 项或关键备注]

---

## 1. 目标范围与验收基线 (Scope & Acceptance)

- **验收人 (Acceptor)**: [需求方 / 指定验收角色]
- **验收场景**: [需求方视角的可观察行为，非内部实现]
- **明确排除项 (Non-Goals)**: [本轮不做范围，防范围蔓延；严禁修改目标外公共契约或弱化测试断言]
- **核心交付与选型**: `[核心模块路径]`、`[测试路径]`、`[联动文档路径]`；选型结论 `[复用方案 / 自研依据]`

---

## 2. 测试策略与级别裁定 (Test Scope)

> 依据 `testing-decision-matrix.md` 四步推理裁定：

- **改动风险**: [LOW | MEDIUM | HIGH]
- **测试接缝 (Test Seams)**: [对外最小可测边界与无需过度 Mock 的契约入口]
- **强制级别**:
  - [x] **L0 静态门禁**: 语法、类型检查与 Lint 零警告
  - [x] **L1 单元测试**: 核心逻辑、边界与异常分支覆盖
  - [ ] **L2 集成测试**: [跨模块接口 / 存储交互 / 全局构建；纯独立单元可豁免]
  - [ ] **L3 端到端测试**: [主干用户链路或 CLI 全流程；局部改动可豁免]
- **豁免理由**: [如：豁免 L3，纯内部重构无外部交互变更]
- **精确验证命令**:
  ```bash
  # L0: [type-check / lint 命令]
  # L1: [unit test 命令]
  # L2/L3: [集成构建 / e2e 命令（若适用）]
  ```

---

## 3. 垂直切片与阶段任务清单 (Vertical Slices & DAG)

> 复选框由主调度独立验真后更新，执行子智能体严禁代改。按端到端可验证垂直切片拆解并标注 DAG 依赖；无冲突同形微改可合批派发。

### Execute：隔离分支与垂直切片实现
- [ ] **Task E-0**: 切出隔离分支、核验基线测试与工具链就绪 | **依赖**: 无
  - **涉及文件**: `[环境/配置文件]` | **验收命令**: `[基线验证命令]`
- [ ] **Task E-1**: [垂直切片 A：端到端最小可运行闭环] | **依赖**: Task E-0
  - **模块指针**: `src/...`, `tests/...` | **验证方式**: `Maintenance-Patch`/纯逻辑先 Red 后 Green；探索/UI/重构按切片行为验证
  - **验收命令**: `[针对 E-1 的 L0/L1 验证命令]`
- [ ] **Task E-2**: [垂直切片 B 或无冲突同形合批任务] | **依赖**: Task E-0（文件零交集可与 E-1 并行）
  - **模块指针**: `src/...`, `tests/...`
  - **验收命令**: `[针对 E-2 的 L0/L1 验证命令]`

### Verify：集成验证、前端条件验收与自适应隔离终审
- [ ] **Task V-1**: 运行裁定 L2 跨模块集成测试、全局构建与适用 L3 E2E
  - **验收命令**: `[L2/L3 与全局构建命令]`
- [ ] **Task V-2（条件 · 仅前端产物交付）**: 运行 `frontend-qa-gate`（日常迭代默认 **Smoke**，发版/重大改动切 **Full**），取得真实磁盘验收证据且 Tier 1 自动化门禁结论为 `PASS`
  - **双轨口径**: Tier 1 校验 `PASS` 即可放行 V-3（`FAIL`/`BLOCKED` 严禁进入）；Tier 2 人工/真机签收项按 `pending_human` 交付人类签收
  - **机械校验**: `python3 <frontend-qa-gate 技能目录>/scripts/check-qa-report.py <qa-evidence.json> --require-verdict=PASS`
- [ ] **Task V-3**: 执行 `dual-round-review` V4.0 自适应隔离对抗审查（默认隔离自验证 R1 红队；仅遇 P0/P1 阻断项争议或高危 Full 审查条件升级 R2 元仲裁）与 Delta Re-Loop（上限 5 次），取得最新提交 **Zero Blockers** 裁决后合并分支
  - **审查交接（可选）**: `scripts/pack-handoff.py review-pkg <base_ref> HEAD --out .goal-loop/review-pkg.md`

### Close：文档联动同步与归档
- [ ] **Task C-1**: 对照 `documentation-sync-matrix.md` 同步 Diátaxis 架构/契约/指南/ADR/CHANGELOG，并运行 `doc-governance` 门禁（若已配置）
- [ ] **Task C-2**: 将本计划状态标记为 `[已完成]`，更新 `Active Checkpoint` 为 `DONE` 并沉淀最终收口摘要

---

## 4. 关键事实与自主裁决日志 (Context & Rulings Log)

- **[YYYY-MM-DD] 事实/根因**: [记录核实后的接口契约、环境边界或故障根因]
- **[YYYY-MM-DD] Ruling**: [执行期非致命歧义的最小可逆自主裁决及依据；触及四类硬停边界必须请示人类]
