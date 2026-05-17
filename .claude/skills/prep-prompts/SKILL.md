---
name: prep-prompts
description: 调 prompt-engineer agent,基于 shots.json + characters Visual Lock 为每个 shot 写即梦生图 prompt,输出到 prompts/ 目录 + _index.json。用户审过 prompts 后走 /render-images。
---

# /prep-prompts

## 触发

`/prep-prompts <series_id> <ep_number>`

## 前置检查

- `episodes/ep<NNN>/shots.json` 存在
- `review.md` 存在且**无 ❌ 阻塞项**（grep "❌" 应该没结果，或者只在 ✅ 段出现）
- characters/*.md 的 Visual Lock 段非空

如果 review 有阻塞项，**拒绝执行**，提示用户先处理。

## 执行步骤

### 1. 调 prompt-engineer
> 为 series `<id>` 第 <N> 集生成即梦生图 prompt。
> 读 shots.json、characters/*.md、bible.md、reference/style-guide.md。
> 输出每个 shot 一份 .txt 到 episodes/ep<NNN>/prompts/，并生成 _index.json。
> 写完报告 prompt 数量、估算成本、建议先抽样测试的 shot。

### 2. 更新 STATE.md
prompts 标 `[x]`，当前等待改成：
```
**当前等待**：用户审 prompts/（重点看人设描述是否锁死）
审过后运行 /render-images <id> <NNN> [--sample s001,s005,s012]
```

## 输出后

**强烈建议**：让用户先选 2-3 个代表性 shot 跑 sample，确认风格和人设对再批量。

报告：
- prompt 总数
- 单 prompt 平均字数
- 估算成本（按 ¥0.1/张 × N 张）
- 推荐 sample 的 shot_id（女主 close-up + 男主 close-up + 多人 wide 各一个）
