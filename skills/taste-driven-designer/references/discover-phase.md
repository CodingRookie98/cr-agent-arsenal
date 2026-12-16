# D1 Discover — 表面模式、模式分流与发散探索

> 目标：打破 LLM 平庸默认（紫渐变 + 对称 Hero + 卡片堆砌 + 空话）。先定表面模式与工作模式，再用跨界隐喻、具体审美锚点与反 Slop 禁忌锚定方向（可选外部种子破冰）。

## 1. 表面模式与工作模式分流

开局必选 `Persuade` 或 `Operate` 其一写入简报，**严禁混用**：

| 表面模式 | 适用产物 | 视觉与节奏 | 禁忌 |
|---|---|---|---|
| **`Persuade`** | 落地页、品牌展示、发布页 | 视觉冲击、不对称节奏、大留白与叙事张力 | 堆砌密集工具控件或长表格 |
| **`Operate`** | 工具、工作台、仪表盘、编辑器 | 高信息密度、极速扫描、克制装饰、稳定反馈 | 巨幅 Hero、浮夸动效或低对比毛玻璃 |

- **Quick Polish（默认 · 应用 UI / 局部重设计 / 打磨）**：选定 `Persuade`/`Operate` 后，写明 3–5 句具体审美锚点与反 Slop 禁忌，直接产出 **1 份**克制且具辨识度的方案实现进入 D2（1–2 轮盲审），无需多简报发散。
- **Art Direction（旗舰落地页 / 品牌重塑）**：完整产 **2–4 份简报**（[design-brief-template.md](../templates/design-brief-template.md)）并排对齐选 1（兼修至多 2）进 D2。

## 2. 破除平庸默认与可选外部种子 (Optional Creative Unblocker)

- **首选破局路径**：直接通过**跨界隐喻**（印刷排版、工业仪表、档案室、地图制图）、**具体审美锚点**与**反 Slop 禁忌**打破平庸默认，不强迫每次开工都生成随机串。
- **可选外部种子（`scripts/generate-seed.py`）**：仅当创意发散陷入趋同僵局，或 Art Direction 需要多方向拉开差异时按需运行（若需随机破冰，口头喊“随机一点”无效，应使用脚本生成的密码学随机串）：

```text
Build/redesign <目标，如 editorial landing page 或 telemetry workspace>.
1. (Optional) Generate seeds: python3 "$SKILL_DIR/scripts/generate-seed.py" -l 128 -c 3
   (团队复现改用 -s <种子词>)
2. Inspect subpatterns: digit frequencies, letter ascender/descender shapes,
   contiguous blocks, segment rhythms, case flips.
3. Map hints to color, layout, typography, and texture in the brief.
Never leak the seed string into visible UI or copy.
```

- **提取维度**：数字（频率定分割比/栏数）、字母形状（高低定节奏）、块状分布（卡片 vs 通栏）、分段节奏（区段长短）、奇偶大小写（强调色与字重）；若使用种子串，**严禁泄露**到可见产物。

## 3. 雄心跨界 Prompt 三步入炉法

1. **宽列不深挖**：让 AI 一句话列出大量高概念方向（`"List bold design languages, one line each. Go broad, not deep."`）。
2. **直觉反应精修**：挑出有共鸣的隐喻（工业控制台、地质层、档案室等），写明好恶交 AI 锐化。
3. **压缩可执行指令**：收敛为 3–5 句具体约束入简报；听起来“会翻车”的破格点子最值得试跑。

## 4. D1 出口检查清单

- [ ] 已定 `Persuade`/`Operate` 且未混用；明确处于 **Quick Polish**（直出 1 份方案）或 **Art Direction**（2–4 份简报并由用户选定）
- [ ] 已落盘具体审美锚点与反 Slop 禁忌；若按需使用了 `generate-seed.py`，可见产物零泄露
