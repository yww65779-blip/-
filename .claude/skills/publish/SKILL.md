---
name: publish
description: 调 seo-optimizer 生成 metadata.json(标题、描述、标签、章节、缩略图 brief)。v1 只生成元数据,人工上传 YouTube;v2 会接 YouTube Data API 自动上传。
---

# /publish

## 触发

`/publish <series_id> <ep_number>`

## 前置检查

- `final.mp4` 存在
- 用户已在 STATE.md 把 final.mp4 标 `[x]`

## 执行步骤

### 1. 调 seo-optimizer
> 为 series `<id>` 第 <N> 集生成 YouTube 元数据。
> 读 script.en.md、bible.md、shots.json（找 thumbnail 候选）。
> 输出 metadata.json 到 episodes/ep<NNN>/。
> 包含：title + 3 个 title 变体、description、tags、chapters、thumbnail_brief、pinned_comment。

### 2. （v2 才做）自动上传
v1 跳过，把 metadata.json 内容用 markdown 渲染到 chat 里让用户复制。

### 3. 更新 STATE.md
- metadata.json 标 `[x]`
- uploaded **不要自动标**，等用户人工上传后回来说 "/mark-uploaded ep<NNN>"

## 输出后

向用户输出**可直接复制**的发布套件：

```
========== READY TO UPLOAD ==========

TITLE:
<title>

DESCRIPTION:
<完整 description>

TAGS:
<tag1>, <tag2>, ...

THUMBNAIL BRIEF:
基于 shot: <shot_id>
画面: <composition>
叠加文字: <text_overlay>
配色: <palette>
→ 用 Photoshop / Canva / Midjourney 出图,1280x720

CHAPTERS (粘到 description):
0:00 The Betrayal
1:30 ...

PINNED COMMENT (发布后置顶):
<pinned_comment>

========== END ==========

下一步：
1. 在 Photoshop/Canva 做缩略图（按 brief）
2. 在 YouTube Studio 上传 final.mp4
3. 粘贴标题/描述/标签
4. 设置缩略图
5. 设置发布时间（推荐美东 18:00-21:00 周一/三/五）
6. 发布后回来说 "/mark-uploaded <id> <NNN>"
```
