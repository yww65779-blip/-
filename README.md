# AI Manga Drama Pipeline

半自动 AI 漫剧生产线，用 Claude Code 当指挥，把英文重生复仇 / 狼人言情题材跑成 YouTube 英文区 5-10 分钟漫剧。

完整说明见 **[CLAUDE.md](./CLAUDE.md)**。

---

## 快速开始

### 1. 配 API 密钥
```bash
cp .env.example .env
# 编辑 .env, 填入:
#   VOLC_ARK_API_KEY    (火山引擎 ARK / 即梦)
#   ELEVENLABS_API_KEY  (英文配音)
```

申请地址：
- 火山引擎 ARK: https://www.volcengine.com/product/ark
- ElevenLabs: https://elevenlabs.io/app/settings/api-keys

### 2. 装依赖
```bash
pip install -r scripts/requirements.txt
sudo apt install -y ffmpeg   # 或 brew install ffmpeg
```

### 3. 验证环境
```bash
python scripts/jimeng_image.py --check
```

### 4. 用示范 series 跑第一集

在 Claude Code 里输入：
```
/new-episode 001-rejected-luna 1 "Luna 在觉醒仪式上被 Damien 当众撕掉婚约"
```

Claude 会调起 screenwriter agent 写剧本，然后停下来等你审。

---

## 完整管线（slash 命令顺序）

```
/new-series   →  /new-episode  →  你审稿
                 ↓
/design-shots →  你审分镜
                 ↓
/prep-prompts →  你审 prompt
                 ↓
/render-images (先 sample 再全量) →  你挑图
                 ↓
/render-videos (最贵的一步,先 sample) →  你挑视频
                 ↓
/voice-over   →  你试听
                 ↓
/assemble     →  你看 final.mp4
                 ↓
/publish      →  你手动上 YouTube
```

每一步都会停下来等你拍板。**不会自作主张连续烧钱**。

---

## 目录速查

| 路径 | 用途 |
|---|---|
| `CLAUDE.md` | 项目指挥中枢 |
| `.claude/agents/` | 5 个专业 agent（编剧 / 分镜 / 提示词 / 连贯性 / SEO） |
| `.claude/skills/` | 9 个 slash 命令 |
| `scripts/` | Python 胶水（调即梦 / ElevenLabs / ffmpeg） |
| `reference/` | 30 条爆款 logline、节拍模板、风格指南、JSON schema |
| `series/001-rejected-luna/` | 起手示范作（狼人+重生双 buff） |

---

## 单集成本预估

- 即梦生图: 30 张 × ¥0.1 ≈ ¥3
- 即梦视频: 30 段 × ¥1 ≈ ¥30
- ElevenLabs 配音: ~3000 字符 ≈ $1.5
- **合计 ≈ $7-10/集**

按每周 2-3 集，月预算 $60-120 硬成本，留出 $200-700 给重抽和试错。

---

## 风险提示

- YouTube 2025-07 起严打"AI Slop"。本管线设计的所有人工审稿节点都是为了过审。**不要为了省时间跳步**。
- 即梦 API 配额按账号给。批量跑前先 `--sample` 验证。
- 80% 的 AI 漫剧频道是亏的（数据来源见 chat 历史）。这管线是必要条件，不是充分条件。剧本质量决定一切。
