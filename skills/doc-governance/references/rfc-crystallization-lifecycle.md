# RFC 提案孵化与结晶流转规程 (RFC-to-Crystallization Lifecycle Guide)

> **定位**：解决 0-to-1 及重大特性立项期「评审需要单文件高内聚」与「稳态运行需要契约与决策分离」之间的矛盾。

---

## 1. 为什么采用“孵化-结晶”两阶段模型？

- **对齐期高内聚**：未定型设计需把背景、目标、契约草案、方案权衡与未决问题集中在**单一 RFC 文档**中评审；若过早打散写入正式文档，评审阻抗陡增、修改易半同步，且会把假想 API 污染进 `reference/` 诱发幻觉代码。
- **稳态期高正交**：定案（`Accepted`）后，将权威契约、不可逆决策与操作指引结晶下沉到正式目录，原 RFC 置为 `Implemented` 封存溯源。

```text
[阶段一: 单文件孵化] docs/proposals/RFC-xxxx-name.md
  背景/目标/验收口径 + 契约草案 + 权衡 + 术语表 + 未决清单 + 决策台账
            │  Accepted (未决问题清零)
            ▼  结晶下沉 (Crystallize)
[阶段二: 稳态文档] reference/(api|models|rules) · explanation/decisions(MADR) · how-to/ · 宿仓 Issue
[原 RFC 归档]     状态置 Implemented + 头部防腐声明（不再增量维护）
```

---

## 2. 阶段一：提案孵化规范 (Proposal Incubation)

### 2.1 存储与命名
- **位置与命名**：`docs/proposals/RFC-{序号}-{短英文kebab-case}.md`（如 `RFC-0001-canvas-collab.md`）；正文沿用项目主语言。

### 2.2 状态机流转 (Status Lifecycle)

```mermaid
stateDiagram-v2
    [*] --> Draft: 起草草案
    Draft --> InReview: 发起评审对齐
    InReview --> InReview: 修订澄清
    InReview --> Rejected: 不可行 (注明原因封存)
    InReview --> Accepted: 关键问题收敛定案
    Accepted --> Implemented: 结晶下沉至稳态文档
    Implemented --> [*]
```

- `Draft`（骨架起草）→ `In Review`（密集评审/推演）→ `Accepted`（未决清零，准予实施）或 `Rejected`（注明原因封存）→ `Implemented`（已落地并结晶封存）。

### 2.3 RFC 精简自洽模板 (RFC Proposal Template)

```markdown
# RFC-{序号}: {特性或架构名称}

> **状态**: Draft | In Review | Accepted | Rejected | Implemented · **负责人**: [姓名] · **日期**: YYYY-MM-DD · **目标里程碑**: [vX.Y]

## 1. 背景与痛点 (Why)
- 现状局限与不做此特性的后果。

## 2. 目标、非目标与验收口径 (Goals, Non-Goals & Acceptance Criteria)
- **Goals**: 本期必须交付的能力。
- **Non-Goals**: 本期明确不做、防止范围蔓延的边界。
- **验收口径 (Acceptance Criteria)**（空缺视为未收敛；AI 定义“怎么测”，需求方定义“算不算达成”）：
  - **验收人 / 裁决人**: [需求方 / 契约冲突最终裁决者]
  - **验收场景**: [用户视角可观察行为]
  - **明确不验收项**: [本轮排除范围]

## 3. 核心设计与契约草案 (How - Technical Draft)
> ⚠️ 定案前仅作探索草案，严禁作为生产基线直接引用。
- **交互链路与异常/降级**：核心用户流程与失败兜底。
- **领域模型草案 (Draft Models)**：核心实体与 Schema 草案。
- **接口与事件契约草案 (Draft APIs)**：Endpoint、Payload 与错误语义草案。

## 4. 备选方案权衡 (Alternatives & Trade-offs)
- **方案 A（选定）**：核心优势与已知代价。
- **方案 B / 维持现状**：未采纳原因。

## 5. 术语表与易歧义对齐 (Glossary — 术语先行，仅收核心与易歧义项)
| 术语 | 一句话可判定定义 | 不包含 (Excludes) | 替代/禁用别名 | 裁决依据 |
|---|---|---|---|---|
| [如：客户] | [已实名并开通结算账户的主体] | [未开户访客] | [禁用：会员] | [统一口述与代码实体] |

> 定案后沉淀至 `docs/reference/rules/glossary.md`（或宿仓既有规则目录）作全库唯一真相源。

## 6. 未决问题清单 (Open Questions)
- [ ] Q1: [待对齐争议点与截止裁决人]

## 7. 决策台账与默认假设 (Decision Ledger & Default Assumptions)
> ⚠️ 收敛证据链，未登记视为未收敛；避免重复提问已决/已排除项。
| 类别 | 编号 | 决策点 / 边界 / 假设 | 结论 / 排除依据 / 推翻回退代价 | 确认人与日期 |
|---|---|---|---|---|
| 已决 | D1 | [如：令牌存储位置] | [明确结论与出处] | [用户 · YYYY-MM-DD] |
| 已排除 | X1 | [如：多租户并发写] | [本期单租户，拓扑不存在] | [用户 · YYYY-MM-DD] |
| 默认假设 | A1 | [如：单次导入 <10 万行] | [LOW；若超限需补分页/流式 +2 天] | [智能体 · YYYY-MM-DD] |
| 矛盾裁决 | C1 | [如：D1 与 D5 冲突] | [以 D1 为准并修订 D5] | [用户 · YYYY-MM-DD] |
```

---

## 3. 阶段二：定案结晶下沉 SOP (Crystallization SOP)

前置条件：RFC 获批准置为 **`Accepted`**，且第 5 节术语表已对齐、第 6 节未决问题清零、第 7 节决策台账与默认假设已登记。按以下 5 步下沉（中小库按宿仓既有目录落地）：

1. **下沉权威契约至 Reference**：将 §3 确认的数据模型、API 契约与状态机/权限规则沉淀至 `docs/reference/`（`models/`、`api/`、`rules/`，含 §5 术语表）。
2. **沉淀重大决策为 MADR**：将 §4 的方案对比与弃选论证提炼为 Append-Only ADR，存入 `docs/explanation/decisions/`（如 `0004-canvas-collab-protocol.md`）。
3. **合并全景至 Architecture**：将确认的架构拓扑与时序图并入 `docs/explanation/architecture/` 对应模块总纲。
4. **补齐操作指引与任务拆解**：若引入新配置/调试命令则沉淀至 `docs/how-to/`，并按宿仓协作方式拆解实施任务。
5. **原提案封存与防腐声明**：将原 RFC 状态改为 **`Implemented`** 并在头部插入防腐声明：

```markdown
> [!IMPORTANT]
> **历史溯源备忘 (Archival Notice)**：本提案已于 YYYY-MM-DD 定案并结晶至系统生产基线，**不再增量维护**。
> - 权威契约：[reference/api/xxx.md](../reference/api/xxx.md) · [reference/models/xxx.md](../reference/models/xxx.md)
> - 架构决策：[0004-xxx.md](../explanation/decisions/0004-xxx.md)
```

> **防断链归档铁律**：原 RFC 可保留在 `docs/proposals/` 或移至 `docs/proposals/archive/`；**若历史审查凭据等 Write-Once 归档仍以相对路径引用该提案，必须原位保留**（历史报告不得改写，移动即造成不可修复断链）。
