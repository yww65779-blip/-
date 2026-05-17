---
name: assemble
description: 调 scripts/ffmpeg_assemble.py 把 videos/ + audio/ + subtitles.srt 拼成 final.mp4。视频按 shots.json 顺序排列,音频按 _timeline.json 对齐,字幕烧入(可选)。
---

# /assemble

## 触发

`/assemble <series_id> <ep_number> [--burn-subs] [--no-music]`

## 前置检查

- `videos/` 里每个 shot 都有 .mp4（与 shots.json 对得上）
- `audio/_timeline.json` 存在
- `subtitles.srt` 存在
- 用户已在 STATE.md 把 videos + audio 标 `[x]`

## 执行步骤

### 1. 调脚本
```bash
python scripts/ffmpeg_assemble.py \
  --episode series/<id>/episodes/ep<NNN> \
  --output final.mp4 \
  --burn-subs    # 可选,直接烧字幕进画面
```

脚本逻辑：
1. 按 shots.json 顺序 concat videos/<shot_id>.mp4
2. 用 _timeline.json 把对应的 audio mp3 mix 到对应时间点
3. 如果有 `reference/bgm/<genre>.mp3` 作为背景音乐，垫底（音量 -20dB）
4. 如果 `--burn-subs`，用 ffmpeg subtitles filter 烧入 srt
5. 输出 1080p H.264 mp4，目标码率 8 Mbps

### 2. 检查输出
- ffprobe 验证时长、分辨率、码率
- 检查文件大小（应该在 30-80 MB）

### 3. 更新 STATE.md
final.mp4 标 `[x]`，当前等待改 "用户终审 final.mp4，OK 后 /publish"

## 输出后

- 报告：最终时长、文件大小、码率
- 提醒用户**在大屏上**看一遍（手机屏幕看不出节奏问题）
- 建议检查清单：
  - [ ] 前 15 秒钩子够不够强
  - [ ] 音画是否同步
  - [ ] 字幕是否有错别字
  - [ ] 结尾 hook 是否有效
