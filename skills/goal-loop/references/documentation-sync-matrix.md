# 文档联动复核矩阵 (Documentation Synchronization Matrix)

代码演进须伴随文档同步，避免下游维护者与智能体产生认知漂移。本矩阵用于 `goal-loop` 的 **`Close`** 阶段，默认按 **Diátaxis 四象限**组织（若项目采用其他目录结构，按职责映射即可）；已配置 `doc-governance` 时，同步完成后运行其断链与一致性门禁。

## 1. Diátaxis 文档联动检查清单

| 象限 / 归档域 | 触发检查条件 | 标准目录示例 | 核心核验与同步动作 |
|---|---|---|---|
| **Tutorials（教程）** | 影响新用户初始安装、快速上手或首个示例命令 | `docs/tutorials/` | 验证并更新端到端上手步骤与示例命令 |
| **How-To（操作指南）** | 新增或变更安装、配置、排障、门禁运行等任务型 SOP | `docs/how-to/` | 更新操作步骤与故障排查条目（现象 → 根因 → 方案） |
| **Reference（技术参考）** | 修改公共接口、CLI 参数/子命令、数据契约、规则或术语 | `docs/reference/` | 同步冷峻事实（参数表、字段约束、红线与术语一致性） |
| **Explanation（深度剖析）** | 新增/重构模块拓扑、重大技术选型（ADR）或调研评估 | `docs/explanation/architecture/`<br/>`docs/explanation/decisions/`<br/>`docs/explanation/analysis/` | 升级架构设计书版本与修订表；沉淀 MADR；归档调研结论 |
| **Proposals（需求提案）** | `Align` 阶段产出的需求确认文档落地 | `docs/proposals/RFC-*.md` | 核验 RFC 状态流转与 4 列决策台账无遗漏、无矛盾 |
| **Project Governance** | 目标交付完成、待办闭环或宿仓要求审计留痕 | `docs/project/plans/`<br/>`docs/project/backlog/`<br/>`docs/project/changelog.md`<br/>`docs/project/reviews/`（按需） | 计划标 `[已完成]` 并写收口摘要；关闭待办、补发布日志；仅当宿仓显式要求审计留痕时核验精简审查摘要 |
| **根级入口（按需）** | 对外暴露新能力、安装入口或全局协作约束变化 | `README.md`、`AGENTS.md`、`docs/index.md` | 仅同步受影响的入口表格与导航指针，不顺手改无关段落 |

## 2. 同步纪律

1. **以真实 Diff 为准**：更新前先运行 `git diff --stat` 核对实际变动范围；文档内命令必须本地可执行，不凭记忆编造。
2. **术语一词一义**：代码、RFC、参考与架构文档使用唯一命名，不引入并行别名。
3. **物理链接与生成物一致**：跨文档相对链接显式保留 `.md` 后缀、零断链；自动生成的索引/机器地图须通过脚本重新生成，不手工篡改。
4. **干净提交**：文档同步采用清晰 Conventional Commits（如 `docs: sync <scope> for <reason>`）；维护多语言文档时同步对应语种。
