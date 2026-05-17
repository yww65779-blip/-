---
name: voice-over
description: 读 script.en.md 的角色标签和情绪标签,调 ElevenLabs API 生成多角色配音 + 时间轴 JSON + SRT 字幕。每集配音成本约 $1-2。
---

# /voice-over

## 触发

`/voice-over <series_id> <ep_number>`

## 前置检查

- `script.en.md` 存在且包含 `<角色名>:` 和 `(emotion: ...)` 标签
- characters/*.md 里每个角色都有 `voice_id`（如果是 "未定" 要停下来让用户在 ElevenLabs 选完再继续）
- `.env` 里 `ELEVENLABS_API_KEY` 已设置

## 执行步骤

### 1. 解析 script.en.md
按行扫描，提取：
```
[
  {"speaker": "Narrator", "text": "...", "emotion": "calm", "voice_id": "..."},
  {"speaker": "Luna", "text": "You promised me forever.", "emotion": "broken whisper", "voice_id": "..."},
  ...
]
```

### 2. 估算成本
按角色台词总字符数估：
- ElevenLabs Creator $22/月 含 100k 字符
- 单集 ~3000 字符 ≈ $0.66
**报告给用户**，超过 5000 字符要二次确认。

### 3. 调脚本
```bash
python scripts/elevenlabs_tts.py \
  --episode series/<id>/episodes/ep<NNN> \
  --emotion-tags true
```

脚本：
- 每行台词调一次 TTS（保留单独文件 audio/<shot_id>_<line>.mp3）
- 同时输出 audio/_timeline.json，包含每段 mp3 的开始/结束时间
- 生成 subtitles.srt（用 timeline 和原文）

### 4. 更新 STATE.md
audio + subtitles.srt 标 `[x]`，当前等待改 "用户试听，OK 后 /assemble"

## 输出后

- 报告：行数、总时长、实际花费
- **建议用户随机抽听 3 段**（女主激烈情绪段 + 男主低沉段 + 旁白段）
- 如果不满意某个 voice，提示用户换 voice_id 再 `/voice-over --retake <shot_id>`
