# 视觉风格 + Prompt 规范（全系列统一）

> ⚠️ 本文件在 v1 基础上做过一次重要修订：从"符号/海报思维"改成"字面剧照思维"。
> 还有一个**未定的风格方向决策**（见下"待定决策"），定了再批量改 prompt。

---

## 0. 待定决策（开始批量写 prompt 前必须先定）
当前选了 **Style C（平面丝网/risograph，3 色）**，但 C 的"概念海报"基因和"沉浸"有拉扯。三选一：
1. **保留 C，内容全字面化**：风格仍是 3 色版画质感，但每张图是写实场景而非图标（删掉 `conceptual poster` 类措辞）。
2. **C 偏写实化**：保留有限色调+颗粒，画面更接近半写实场景。
3. **改用方案 B（哑光写实）**：要极致沉浸，写实最稳。
> 推荐先研究两个参考视频（见 README）再拍板。

---

## 1. 选定风格：C — 3 色版画 / risograph
**关键特征**：限定 3 色（deep teal / ochre / cream）、平涂大色块、颗粒质感、强负空间。

**母版后缀（v2，已去掉诱导图标的 "conceptual poster"）**：
```
flat textured screenprint / risograph illustration, limited 3-color palette of deep teal, ochre and cream, bold flat shapes with visible grain texture, naturalistic staging of a real scene, strong negative space for subtitles --ar 16:9
```

---

## 2. 最高原则：画面 = 旁白此刻描述的那个场景的"定格剧照"
观众听到什么，就看到**那件事正在发生**。不是它的隐喻、不是图标、不是信息图。
一旦观众要停下来"解码这张图什么意思"，沉浸就断了 → 出戏 → 掉观众。

## 3. Prompt 避坑清单（每条出手前自查）

### A. 字面，不隐喻（最重要，v1 在这翻过车）
- ❌ "瘟疫顺山而下" → 画一缕"代表病菌"的雾（隐喻，出戏）
- ✅ → 画**清晨死寂的山村**：门口裹毯瘫倒的人影、无人照看的牲口、一个老人呆望——直接看见瘟疫的后果
- 抽象句一律找**具体载体**（真实人/地/物的场景），不是象征符号。

### B. 禁用 explainer 手法
分屏、图标排列、对比静物、信息图——全删，这些是讲解类频道的语言，杀沉浸。

### C. 空间 / 方位
- ❌ left / right / next to A（模型常搞反）
- ✅ 景深层次（foreground / upper two-thirds / center）+ 明确机位（high-angle / eye-level / low-angle）
- ✅ 一张图只给一个景别 + 一个机位

### D. 物理 / 比例 / 数量
- ❌ 精确数字（人数/手指/物件数 AI 不可靠）→ ✅ a tiny cluster / a vast mass / a single / a few
- 悬殊靠相对面积表达；无支撑物体明确接触面

### E. 解剖 / 人物
- ❌ 近景脸和手 → ✅ silhouettes / faceless / distant figures 绕开畸形

### F. 语义
- ❌ 否定词（no people）模型常无视 → ✅ 正面词（empty / deserted / silent）
- ❌ 一词多义（arms / crown）换无歧义词
- ❌ 元素堆太多 → 每图守 3 层：一个主体 + 一个环境 + 一个情绪

### G. 一致性
- 每条都带母版后缀；不混写实词（photorealistic / cinematic lighting）与平面风互斥

## 4. 旁白—画面耦合
1. 每张图只可视化旁白里那"一个焦点"（主角名词 / 动作）
2. 抽象旁白 → 具体载体场景（见 A）
3. 回指元素复现（金轿 / 钢盔）当线索串住观众
4. 钩子句、转折句配最强对比构图
5. 主动留负空间给字幕

## 5. Before / After 示范（v1 错 → v2 对）
| 旧（图标/隐喻 ❌） | 新（字面剧照 ✅） |
|---|---|
| 空村 + "代表病菌"的雾 | 清晨死寂山村，门口裹毯瘫倒的人影、无人照看的牲口、老人呆望 |
| 分屏：书页 vs 结绳 quipu | 烛光下几名西班牙军官围读旧信，手指点纸、神情了然 |
| 钢剑/马/枪/书四图标排一排 | 战后硝烟广场，钢甲士兵牵马、火枪在肩，立于狼藉中（四样武器自然在场） |
| 钢剑 vs 木棒对比静物 | 交手特写：钢剑劈在木盾上木屑飞溅，钢甲之手对赤膊持棒之手 |

> 当前 `episodes/ep001/script.json` 里的 prompt 是 **v1（旧符号思维）**，需按本文件 v2 原则重写。
