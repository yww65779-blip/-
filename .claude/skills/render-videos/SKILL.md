---
name: render-videos
description: 批量调即梦 i2v API,把 images/ 里的关键帧转成 5 秒视频片段,输出到 videos/。这是单集最贵的一步(每段 ¥1),必须明确确认才执行。
---

# /render-videos

## 触发

`/render-videos <series_id> <ep_number> [--sample s001] [--motion-prompt-file motion.md]`

## 前置检查

- `episodes/ep<NNN>/images/` 至少有 N 张图（N = shots.json shot 数）
- 用户已在 STATE.md 里把 images 标 `[x]`（确认挑图完）
- shots.json 存在（脚本要读每个 shot 的 action 和 camera 字段生成运动 prompt）

## 强制确认

**这是最贵的一步**。每次执行前**必须**明确报价：
```
即将生成 30 段视频，每段 5 秒，预估成本 ¥30。
sample 模式：先跑 3 段验证（¥3）。
继续吗？建议先 --sample s001,s015,s028（开头/中段/结尾各一个）。
```

## 执行步骤

### 1. 为每个 shot 构造 motion prompt
读 shots.json 对应 shot 的 `action` 和 `camera`，转成中文运动描述：
- camera: dolly-in → "镜头缓慢推进"
- camera: tracking → "镜头跟随人物水平移动"
- action 字段原样作为动作描述

### 2. 调脚本
```bash
python scripts/jimeng_video.py \
  --episode series/<id>/episodes/ep<NNN> \
  --shots s001,s015,s028 \
  --duration 5
```

脚本：
- 上传 images/<shot_id>.png 作为首帧
- 提交 motion prompt
- 轮询任务直到完成（即梦视频是异步任务，可能要 30-60 秒）
- 下载到 videos/<shot_id>.mp4
- 失败记录到 videos/_failed.json

### 3. 更新 STATE.md
全跑完：videos `[x]`，当前等待改 "用户看视频片段，挑保留 / 重抽，然后 /voice-over"

## 输出后

- 总段数 + 成功率 + 实际花费
- **强烈建议**用户在 VLC / 浏览器里看一遍，标记需要重抽的
- 提醒：如果 > 20% 段需要重抽，可能是 motion prompt 不对，先改再重抽
