# 上下文工程与持久化规范 (Context Engineering & Persistence)

长程任务中，上下文窗口是易失内存，文件系统才是跨会话唯一真相源。本规范以**单计划文件 + 事件驱动落盘**防止上下文腐化，确保重启或压缩后秒级恢复。

## 1. 单计划唯一真相源 (Single Plan SSOT)

- **唯一持久化锚点**：计划文件（`docs/project/plans/YYYY-MM-DD-<feature>.md`）及其头部 `Active Checkpoint` 承载全部进度、复选框、关键事实与自主裁决；**不建并行派发账本或冗余状态文件**。
- **`.goal-loop/` 严格按需**：仅在使用 `scripts/pack-handoff.py` 生成临时交接包，或将超长构建/测试原始日志卸载至 `.goal-loop/scratchpad.md`（主调度串行日志）或 `.goal-loop/logs/<task-id>.log`（并行子切片按任务隔离日志）时按需创建（建议加入 `.gitignore`），结项后可安全清理。

---

## 2. 事件驱动落盘与变化驱动汇报 (Event-Driven Persistence & Updates)

仅在以下 **4 类关键事件** 落盘更新，不打断并行只读探索；对外进度同步同样遵循**变化驱动**——在阶段里程碑、关键发现或方向变动（趁用户仍可干预前）发简明说明，等待或无实质变化时跳过例行汇报：
1. **阶段切换 / 通道升降级**：`Align / Plan / Execute / Verify / Close` 流转或三轨重判时立即更新 `Active Checkpoint`；
2. **关键根因或契约确立**：定位故障根因、做出 `Ruling:` 裁决或确认关键接口签名后，立即写入计划 Context Log；
3. **大块探索收敛**：一组并行只读检索结束后，一次性沉淀高信息密度结论（超长原始日志卸载至 `.goal-loop/scratchpad.md` 并只保留路径指针）；
4. **上下文压缩前（PreCompact）与挂起前**：接近窗口上限、切后端或等待异步子任务前刷新检查点。

---

## 3. 读写决策矩阵

| 触发场景 | 动作 | 操作要求 |
|---|:---:|---|
| **完成编辑/写入** | 验真读 | 严格 **Read-Modify-Verify**：用 `git diff`、关键行回读或退出码确认生效 |
| **测试/构建结束** | 记结论 | 提炼退出码、通过数与核心报错行入检查点，长堆栈按需入 `scratchpad.md` |
| **开启新切片** | 定向读 | 读取对应切片目标与相关模块指针，并行批量读所需文件 |
| **编译/单测报错** | 精准读 | 仅读取报错指向的具体文件与行段，不做无关全库扫描 |
| **中断/重启恢复** | 恢复读 | 首选读计划头部 `Active Checkpoint` 与 `- [x]` 清单，配合 `git status -s` 恢复状态机 |

---

## 4. 跨会话断点恢复 SOP (4 Steps)

1. **读锚点**：打开 `docs/project/plans/` 下活跃计划，读取头部 `Active Checkpoint`；
2. **找断点**：扫描任务清单定位首个未勾选 `- [ ]` 项（跳过已标 `parked` 的受阻项）；
3. **核磁盘**：运行 `git status -s` 与对应验证命令，排查是否已发生 Silent Landing（代码已落盘但状态未更新）；
4. **定续跑**：已落盘且测试全绿则补勾 `- [x]` 推进下一项；部分落盘或失败则从断点续跑并简明汇报。

---

## 5. Compact `Active Checkpoint` 标准块 (6–7 Lines)

```markdown
## 🚀 活跃状态与检查点 (Active Checkpoint)
- **通道 / 阶段**: [Heavy | Fast-Track | Maintenance-Patch] / [Align | Plan | Execute | Verify | Close | DONE]
- **当前任务 / 重试**: [无 | Task E-1]（重试 0/3 · Delta Re-Loop 0/5）
- **最近验证**: [无 | Exit Code 0, X passed]
- **最新提交**: [无 | Commit SHA]
- **在途异步任务**: [无 | 异步派发时记一行任务/基线]
- **阻断 / 备注**: [无 | parked 项或关键备注]
```

## 6. 批次同步抗膨胀

- **切片级**：验真后仅精准编辑对应复选框（`- [ ]` → `- [x]`）与 `Active Checkpoint`；
- **阶段级**：阶段通过后集中沉淀里程碑结论与 `Ruling:`，杜绝碎屑式逐行追加。
