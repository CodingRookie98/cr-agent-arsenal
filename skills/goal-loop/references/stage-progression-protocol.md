# 五阶段推进与三轨分流规程 (Stage Progression & Track Triage)

本规程定义 `goal-loop` V4.0 从 `Align` 到 `Close` 的推进法则与三轨分流策略：复杂目标守住门禁，清晰任务避免流程空转。

## 1. 三轨判定矩阵 (Track Triage Matrix)

启动前按风险与复杂度分流；**不以改动文件数（如 `>2 文件`）机械触发 Heavy Track**。范围清晰、模式一致的常规局部或多文件改动，直接走 Fast-Track 或跳过 `goal-loop`。

| 判定维度 | Heavy Track（重型主航道） | Fast-Track（敏捷轻量） | Maintenance-Patch（存量维护） |
|---|---|---|---|
| **核心特征** | 跨会话/多阶段目标、核心架构演进或 0→1 新能力 | 单会话可收敛、目标与边界清晰的常规改动 | 存量故障定位与修复：目标是"改对"而非"改设计" |
| **契约稳定性** | 变更公共 API、持久化 Schema、核心数据模型或状态机 | 不改动公共外部契约与数据模型 | **契约不变**：仅纠正既有接口语义内缺陷 |
| **不确定性** | 技术选型未决、陌生依赖或并发/一致性高风险 | 模式成熟已知，实现路径明确 | 故障现象明确，根因待定位收敛 |
| **阶段裁剪** | 全量 `Align → Plan → Execute → Verify → Close` | 豁免 `Align`，走轻量 `Plan → Execute → Verify → Close` | 豁免 `Align` 与重型拆解，保留极简计划、复现回归与 Diff 边界锁 |

> **优先级与升降级**：「维护 vs 演进」先于改动范围判定。Fast-Track 或 Maintenance-Patch 执行中若发现必须改动公共契约或暴露未知高风险，立即升级为 Heavy Track 并补做 `Align` / 契约核准，变更写入计划 `Active Checkpoint`。

---

## 2. 存量维护通道 (Maintenance-Patch)

- **准入条件（须同时满足）**：① 契约不变；② 目标是修复既有行为缺陷而非重设计；③ 改动可被局部链路回归测试覆盖。
- **强制保留项**：3-Tries 熔断（根因未明禁盲改）、修复前先复现（Red）、回归测试与修复同一原子提交（Green）、Diff 严格锁在根因路径禁顺手重构、触及公共契约立即升级 Heavy Track。
- **节拍**：并行只读定位并落盘根因 → 编写必败回归测试（Red）→ 最小修复（Green）→ 裁定测试 Exit Code 0 原子提交 → 独立隔离红队审 Diff 边界 → 同步 CHANGELOG/排障记录。

---

## 3. 五阶段执行细则

### 阶段 1：`Align` — 意图对齐、假设压力测试与技术选型（仅 Heavy Track）

智能体原生使用**并行只读与检索工具**完成探查与对齐，无需探测或强制安装第三方外部技能：
1. **意图与方案对比**：先核查既有代码事实，再给出 2–3 个可执行方案（权衡、改动面、回滚成本），取得 **User Nod** 后再向下推进。
2. **假设压力测试**：对齐核心术语与歧义边界，对隐式假设、并发/安全/回滚做红队自检；若已装配 `clarification-protocol` 则复用其 4 列决策台账，需求确认文档落盘 `docs/proposals/RFC-{NNNN}-{slug}.md`（状态 `In Review`）。
3. **技术选型调研**（引入新依赖或复用 vs 自研抉择时触发）：按「本地既有封装 → 开源生态检索 → 官方文档核验」三级查证，结论落盘 `docs/explanation/analysis/YYYY-MM-DD-<topic>.md`。优先复用成熟方案，自研必须书面辩护。
- **准出门禁**：取得 User Nod 与选型共识，方可进入 `Plan`。

### 阶段 2：`Plan` — 实施方案、测试定级与垂直切片 DAG（三轨按需详略）

1. 按 [goal-plan-template.md](../templates/goal-plan-template.md) 创建 `docs/project/plans/YYYY-MM-DD-<feature>.md`，初始化 `Active Checkpoint` 与需求方验收口径（Acceptance Criteria）；承接 `Align` 已决台账与默认假设，**禁止回头重复采访已决需求**。
2. 按 [testing-decision-matrix.md](testing-decision-matrix.md) 输出《测试策略裁定书》（先识别模块最小可测边界 **Test Seams**，再定风险级别、L0–L3 精确命令与豁免理由）。
3. **垂直切片自治（Vertical Slice Autonomy）**：按端到端可编译、可独立行为验证的**垂直切片**拆解并标注 DAG 依赖（不按技术层水平切碎，不机械拆成细碎步骤）；每个切片的交接契约遵循 [host-adapters.md](host-adapters.md) 的垂直切片交接规约（Maintenance-Patch 豁免重型拆解）。
- **准出门禁**：验收口径明确、测试裁定书与 `- [ ]` 切片清单齐备。

### 阶段 3：`Execute` — 隔离分支垂直切片实现与验证

1. **隔离分支与默认后端**：切出独立功能/修复分支（禁直接改主干）；按 [host-adapters.md](host-adapters.md) 自动采用宿主最优隔离后端或内联执行，开工前不弹强制问卷。
2. **务实验证优先（Pragmatic Verification-First）**：
   - `Maintenance-Patch` 与纯算法/状态机逻辑：**严格 Red → Green → Refactor**（先写必败单测，再写最简实现）；
   - 架构探索、UI 交互与跨模块重构：允许先落地端到端垂直切片，再以裁定 L0/L1 测试完成行为验证，避免伪单测空转。
3. **新鲜验真与原子提交（Fresh Verification）**：任何编辑（含末次微调）后既有的“全绿”记录立即作废——必须重新实跑裁定 L0/L1 并核验完整输出与 Exit Code 0，严禁凭记忆推断通过；验证通过后使用 Conventional Commits 原子提交，主调度独立复核 `git diff` 与命令结果后再更新计划复选框与 `Active Checkpoint`。

### 阶段 4：`Verify` — 集成构建、前端条件验收与自适应隔离终审

1. **集成与构建验证**：运行裁定 L2 跨模块集成测试、全局构建与适用 L3 E2E，全部 Exit Code 0。
2. **前端产物验收（条件 · 仅前端产物交付，位于独立审查前）**：
   - 涉及视觉/交互设计时前置 `taste-driven-designer`，随后执行 `frontend-qa-gate`（日常迭代默认 **Smoke** 模式，发版或重大改版切 **Full** 模式）；
   - Tier 1 真实磁盘证据须经 `python3 <frontend-qa-gate 技能目录>/scripts/check-qa-report.py <qa-evidence.json> --require-verdict=PASS` 校验退出码 0 放行；Tier 2 人工/真机项按 `pending_human` 交付人类签收，不构成无头死锁。
3. **自适应隔离对抗终审（联动 `dual-round-review` V4.0）**：
   - **默认隔离 R1 自验证红队**：派发与编码者隔离的独立子智能体，锁 `BASE..HEAD` Diff 边界穿透核查逻辑缺陷、竞态/资源泄漏与运行时安全，并对疑点自证复核；
   - **条件升级 R2 元架构师仲裁**：仅当 R1 检出 P0/P1 阻断项存在争议，或属于高危 Full 审查（核心架构、公共契约、鉴权/交易/并发/数据一致性）时升级 R2 裁决；
   - **Delta Re-Loop**：若 `Blockers > 0`，根因修复并提交后必须以新基线重跑 Delta 复核（上限 **5 次**，触顶按 [failure-recovery-protocol.md](failure-recovery-protocol.md) 升级人类裁决）；阻断项清零后合并分支。

### 阶段 5：`Close` — 文档联动同步与计划归档

1. 对照 [documentation-sync-matrix.md](documentation-sync-matrix.md) 同步受影响文档；项目已配置 `doc-governance` 时运行断链与一致性门禁。
2. 将计划状态更新为 `[已完成]`，在 `Active Checkpoint` 标记 `DONE` 并写入简洁收口摘要，完成闭环。
