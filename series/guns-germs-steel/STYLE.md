# 视觉风格 + Prompt 规范（全系列统一）

## 选定风格：C — 平面丝网 / risograph 概念海报
**关键特征**：限定 3 色（deep teal / ochre / cream）、平涂大色块剪影、丝网/risograph 颗粒、
强负空间、概念海报感（非写实）。

**母版后缀**（每条 prompt 末尾固定带）：
```
flat textured screenprint / risograph illustration, limited 3-color palette of deep teal, ochre and cream, bold flat silhouettes, visible grain texture, strong negative space, conceptual poster look --ar 16:9
```

## Prompt 避坑清单（每条出手前自查）

### 1. 空间 / 方位
- ❌ 不用 left / right / next to A（模型常搞反）。
- ✅ 用景深层次（foreground / upper two-thirds / center）+ 明确机位
  （high-angle / eye-level / low-angle / bird's-eye）锁定空间。
- ✅ 一张图只给一个景别 + 一个机位，绝不同时 aerial 又 close-up。

### 2. 物理 / 比例 / 数量
- ❌ 不写精确数字（AI 不会数数：人数、手指、物件数都不可靠）。
- ✅ 用 a tiny cluster / a vast mass / a single / a few；悬殊靠相对面积表达。
- ✅ 无支撑物体明确接触面（resting on / carried on）。

### 3. 解剖 / 人物（C 风格天然规避，用足）
- ❌ 不要近景脸和手。
- ✅ 用 bold silhouettes / faceless / distant figures 绕开畸形问题。

### 4. 语义歧义
- ❌ 否定词（no people / without）模型常无视 → 改正面词（empty / deserted / silent）。
- ❌ 一词多义（arms / crown）换无歧义词。
- ❌ 元素堆太多 → 每图守 3 层：一个主体 + 一个环境 + 一个情绪。

### 5. 风格一致性
- ✅ 每条都带母版后缀，否则跨图颜色/质感漂移。
- ❌ 不混写实词（photorealistic / cinematic lighting / ray tracing），与平面风互斥。

## 旁白—画面耦合原则（高于美观）
1. 每张图只可视化旁白里那"一个焦点"（主角名词 / 动作）。
2. 抽象旁白（病菌、信息差）必须翻成具象符号（雾、结绳 quipu）。
3. 回指元素复现（金轿 / 钢盔 / quipu）当线索，串住观众。
4. 钩子句、转折句配最强对比构图。
5. 主动留负空间给字幕（Style C 的 strong negative space 正好）。
