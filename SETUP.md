# 本地环境设置（终端版 Claude Code）

转本地跑这个项目，按下面一次性配好。本地走你自己的网络，**没有云端的出口白名单限制**，
Tavily / 即梦 ARK / ElevenLabs / yt-dlp 都能直连。

## 1. 前置软件
| 软件 | 用途 | 安装 |
|---|---|---|
| Claude Code CLI | 终端版助手 | https://claude.com/claude-code |
| Python 3.10+ | 跑 scripts/ | python.org / brew / apt |
| ffmpeg | 拼接/字幕/成片 | `brew install ffmpeg` / `apt install ffmpeg` |
| yt-dlp（可选） | 抓 YouTube 字幕做研究 | `pip install yt-dlp` |
| git | 拉仓库 | 系统自带/官网 |

## 2. 拉仓库 + 装依赖
```bash
git clone <这个仓库的地址>
cd -
git checkout claude/great-hamilton-htbvlr   # 当前开发分支，成果都在这

python -m venv .venv
source .venv/bin/activate                   # Windows: .venv\Scripts\activate
pip install -r scripts/requirements.txt
```

## 3. 配置 .env（重要：.env 不进 git，本地要自己建）
`.env` 被 `.gitignore` 忽略，clone 下来**没有**它，只有 `.env.example`。
```bash
cp .env.example .env
```
然后编辑 `.env` 填真 key：

| 变量 | 必需性 | 申请地址 |
|---|---|---|
| `VOLC_ARK_API_KEY` | 🔴 生图必需 | https://www.volcengine.com/product/ark |
| `TAVILY_API_KEY` | 🟡 联网研究用 | 已有: `tvly-dev-2Zgq...`（在 Tavily 后台可查/轮换） |
| `ELEVENLABS_API_KEY` | ⚪ 仅当让 Claude 配音 | https://elevenlabs.io/app/settings/api-keys |

> 即梦模型 ID / base url / 默认 voice id 已在 `.env.example` 里给了默认值，一般不用改。

## 4. 验证（确认环境通了）
```bash
ffmpeg -version                  # 出版本号即可
python -c "import requests"      # 不报错即可
# 生图冒烟测试（确认 ARK key + 网络通；会产生少量费用 ~¥0.1）：
python scripts/jimeng_image.py --help
```

## 5. 接着干什么
进 Claude Code 后，把 `series/guns-germs-steel/README.md` 第 6 节的"开场指令"
粘给它，它会带你从"研究参考视频 → 定风格 → 重写 prompt"继续。

> 成本意识：生图前 Claude 会确认；不要无脑批量重抽（每集硬成本约 $7–10）。
