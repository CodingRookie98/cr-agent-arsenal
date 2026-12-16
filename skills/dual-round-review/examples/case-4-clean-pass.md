# 实战案例 4: 第一性原理合规实现（阻断项清零，准予交付）

## 1. 场景背景与代码 Diff
开发者重构了状态机的状态跳转逻辑，基于不可变状态模型实现了严格的原子流转与异常隔离：

```diff
--- a/src/machine/taskStateMachine.ts
+++ b/src/machine/taskStateMachine.ts
@@ -15,10 +15,18 @@ export type TaskState = "idle" | "running" | "paused" | "failed" | "completed";
 
+const VALID_TRANSITIONS: Record<TaskState, readonly TaskState[]> = {
+  idle: ["running"],
+  running: ["paused", "completed", "failed"],
+  paused: ["running", "failed"],
+  failed: ["idle"],
+  completed: ["idle"],
+};
+
 export function transitionState(current: TaskState, next: TaskState): TaskState {
+  const allowed = VALID_TRANSITIONS[current];
+  if (!allowed?.includes(next)) {
+    throw new IllegalStateTransitionError(current, next);
+  }
   return next;
 }
```

---

## 2. 第一轮红队审查 (Round 1 Output)
* **红队攻击推演**：
  * 状态机白名单明确，消除了非法状态飞跃可能；
  * `VALID_TRANSITIONS` 为不可变冻结字面量，无副作用；
  * 抛出具名领域异常 `IllegalStateTransitionError`，契约明确；
  * 未发现资源泄漏、竞态死锁或浅层创可贴逻辑。
* **判定候选**：无阻断项。提出 1 个 P3 优化建议：可使用 `as const` 进一步锁定对象类型推导。

---

## 3. 自适应放行与 Full 模式元审判裁决
* **Adaptive（默认模式）**：R1 已确认 0 个 P0/P1 阻断项（仅 1 条 P3 建议），主智能体**免派 R2**，直接记入待办并准予交付。
* **Full（高危双轮模式 · 如核心状态机显式指定双轮）**：
  * R2 核查确认实现干净、精炼且符合第一性原理；`as const` 建议有益但当前 `Record<TaskState, readonly TaskState[]>` 已类型安全，归为 P3 待办。
* **最终裁决**：
  * 🔴 阻断项：0 个
  * 🟡 优化建议：1 个（P3，记入待办）
  * ⚪ 驳回项：0 个
* **交付判定**：✅ **准予交付 (PASS)**。
