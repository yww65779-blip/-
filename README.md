# AI Manga Drama Pipeline

一个基于 **Claude Code** 的半自动 AI 漫剧生产线，瞄准 YouTube 英文市场。

## 快速开始

```bash
# 1. 装依赖
pip install -r scripts/requirements.txt

# 2. 复制环境变量模板
cp .env.example .env
# 编辑 .env 填入即梦 / ElevenLabs 的 API key

# 3. 在 Claude Code 里跑：
/new-series          # 起一部新剧
/new-episode         # 起一集
/design-shots        # 剧本 → 分镜
/render-images       # 分镜 → 图
/render-videos       # 图 → 视频
/voice-over          # 剧本 → 配音
/assemble            # 拼成片
/publish             # 生成 YouTube 元数据
```

## 目录

- `.claude/agents/` — 5 个专业 agent（编剧、分镜、提示词、连贯性、SEO）
- `.claude/skills/` — 标准化工作流（slash 命令）
- `scripts/` — Python 胶水（调即梦 / ElevenLabs / ffmpeg）
- `series/` — 所有剧集的内容资产
- `reference/` — 爆款 logline 库、节拍模板、风格指南

## 见 [CLAUDE.md](./CLAUDE.md) 了解完整使用规则
