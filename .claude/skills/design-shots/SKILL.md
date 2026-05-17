---
name: design-shots
description: 调 shot-designer agent 把已审定的 script.md 切成 25-35 个结构化分镜,输出 shots.json。然后调 continuity-checker 跑一遍连贯性审查,输出 review.md。用户审过 shots.json 再走 /prep-prompts。
---

# /design-shots

## 触发

`/design-shots <series_id> <ep_number>`

例：`/design-shots 001-rejected-luna 1`

## 前置检查

- `series/<id>/episodes/ep<NNN>/script.md` 必须存在
- `script.en.md` 必须存在
- STATE.md 里 script.md 必须是 `[x]`（用户已审）

如果 STATE.md 显示用户还没审，停下来确认：
> "STATE 显示剧本还在审稿队列。确认要继续生成分镜吗？(yes/no)"

## 执行步骤

### 1. 调 shot-designer
> 为 series `<id>` 第 <N> 集生成分镜表。
> 读 episodes/ep<NNN>/script.md + script.en.md + characters/*.md + reference/shots-schema.json。
> 输出 shots.json 到 episodes/ep<NNN>/。
> 写完报告 shot 数量、总时长、缩略图候选、需要优化的 scene。

### 2. 调 continuity-checker
> 为 series `<id>` 第 <N> 集做连贯性审查。
> 读 bible.md、characters/*.md、script.md、script.en.md、shots.json。
> 输出 review.md 到 episodes/ep<NNN>/。
> 必须列出 ❌ 阻塞项、⚠️ 警告项、✅ 通过项。

### 3. 更新 STATE.md
把 shots.json 和 review.md 标记为 `[x]`，当前等待改成：
```
**当前等待**：用户审 shots.json 和 review.md
- 若 review.md 有 ❌ 阻塞项,先修剧本/分镜
- 若全部通过,运行 /prep-prompts <id> <NNN>
```

## 输出后

报告：
- shots.json 总 shot 数 + 总时长
- review.md 里 ❌ 项数量 / ⚠️ 项数量
- **如果有 ❌**：列出来，明确告诉用户**不要直接出图**
- **如果全通过**：告诉用户可以走 /prep-prompts

**不要**自动调 prompt-engineer。
