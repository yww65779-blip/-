---
name: render-images
description: 批量调即梦生图 API。读 prompts/_index.json,跑 scripts/jimeng_image.py,输出到 images/ 目录。支持 --sample 模式只跑指定 shot。出图后人工挑图、不满意的标记 _retake 让用户决定是否重抽。
---

# /render-images

## 触发

`/render-images <series_id> <ep_number> [--sample s001,s005,s012] [--retake s003]`

## 前置检查

- `episodes/ep<NNN>/prompts/_index.json` 存在
- `.env` 里 `VOLC_ARK_API_KEY` 已设置（不能 Read .env，但可以 `python scripts/jimeng_image.py --check` 让脚本自查）
- 估算成本告知用户

## 模式

### Sample 模式（默认推荐）
`--sample s001,s005,s012` → 只跑这几个 shot，验证风格

### 全量模式
不带 sample → 跑所有 shot
**必须先警告成本**：
> "即将生成 30 张图，预估成本 ¥3。继续吗？(yes/no)"

### Retake 模式
`--retake s003` → 只重跑指定 shot，旧图备份到 images/_old/

## 执行步骤

### 1. 读 _index.json，构造任务列表

### 2. 调脚本
```bash
python scripts/jimeng_image.py \
  --episode series/<id>/episodes/ep<NNN> \
  --shots s001,s005,s012 \
  --aspect 16:9
```

脚本会：
- 读每个 shot 的 .txt prompt
- 调即梦 API
- 下载图片到 images/<shot_id>.png
- 失败的 shot 记到 images/_failed.json

### 3. 监控输出
- 每跑完 1 张报告进度（"5/30 done, last shot s005 ✅"）
- 失败立即停下来报告（不要重试烧钱）

### 4. 更新 STATE.md
全部跑完后：
- 如果全成功：images 标 `[x]`，当前等待改成 "用户挑图，运行 /render-videos"
- 如果有失败：列出失败的 shot + 报错原因，让用户选重抽还是改 prompt

## 输出后

- 报告：总张数、成功/失败、实际花费
- 推荐用户先看几张关键 close-up，确认人设是否一致
- **不要**自动走 /render-videos
