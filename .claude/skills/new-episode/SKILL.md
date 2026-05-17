---
name: new-episode
description: 起一集新剧,创建 series/<id>/episodes/ep<NNN>/ 目录,调用 screenwriter agent 写初稿剧本(script.md + script.en.md),写 STATE.md 标记进度。用户审过剧本后再走 /design-shots。
---

# /new-episode

## 触发

用户输入：`/new-episode <series_id> <ep_number> "<ep logline 中文>"`

例：`/new-episode 001-rejected-luna 1 "Luna 被当众撕掉婚约,逃进雪林"`

## 参数

1. `<series_id>`: 已存在的 series 目录名
2. `<ep_number>`: 整数（1-120）
3. `<ep_logline>`: 这一集的核心冲突，一句话中文

## 执行步骤

### 1. 校验
- `series/<series_id>/bible.md` 必须存在
- `series/<series_id>/characters/` 至少有 1 个 .md 且 Visual Lock 段已填（grep "Visual Lock" 然后检查下面有内容）
- `series/<series_id>/episodes/ep<NNN>/` 必须**不存在**（防覆盖）

任一不满足，停下来报告。

### 2. 创建目录
```bash
mkdir -p series/<id>/episodes/ep<NNN>/{prompts,images,videos,audio}
```

NNN 是三位补零（ep001, ep012, ep105）。

### 3. 写初始 STATE.md
```markdown
# Episode <NNN> State

**Logline**: <ep_logline>
**Created**: <date>

## 进度
- [ ] script.md (中文剧本)
- [ ] script.en.md (英文台词)
- [ ] review.md (连贯性审查)
- [ ] shots.json (分镜表)
- [ ] prompts/ (生图提示词)
- [ ] images/ (生图)
- [ ] videos/ (视频片段)
- [ ] audio/ (配音)
- [ ] subtitles.srt
- [ ] final.mp4
- [ ] metadata.json
- [ ] uploaded

## 当前等待
**初稿剧本生成中...**

## 用户审稿队列
（无）
```

### 4. 调 screenwriter agent

用 Agent 工具调起 `screenwriter`，prompt 内容：
> 为 series `<id>` 写第 <N> 集剧本。
> 本集 logline：<ep_logline>
>
> 先读 series/<id>/bible.md、outline.md、characters/*.md、reference/beat-sheets.md，然后写 script.md 和 script.en.md 到 episodes/ep<NNN>/。
>
> 写完报告核心钩子、超出 outline 的创作决策、不确定的地方。

### 5. 更新 STATE.md
script.md 和 script.en.md 都生成后，把对应 `[ ]` 改成 `[x]`，把"当前等待"改成：
```
**当前等待**：用户审稿剧本 (script.md + script.en.md)
审过后运行 /design-shots <series_id> <NNN>
```

### 6. 把 review 队列加进去
在 "用户审稿队列" 段加：
```
- ep<NNN>: 剧本初稿待审 (<date>)
```

## 输出后

向用户报告：
- 剧本核心钩子
- 哪几个地方建议人工 review
- 下一步运行 `/design-shots <id> <NNN>`

**绝对不要**自动调 shot-designer。剧本必须人工拍板。
