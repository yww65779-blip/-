---
name: new-series
description: 创建一部新的 AI 漫剧 series 骨架(bible / outline / characters 模板)。用户提供 series id + 题材(werewolf/billionaire/revenge) + 一句话 logline,自动生成 series/<id>/ 目录和初始文件。
---

# /new-series

启动一部新作的标准流程。

## 触发场景

用户输入类似：
- `/new-series 002-billionaire-janitor billionaire "霸总扮成清洁工试探未婚妻"`
- `/new-series 001-rejected-luna werewolf "被拒绝的 Omega 重生成血月女王"`

## 参数

1. `<series_id>`: 三位数字编号 + 短横线 + 英文别名（如 `001-rejected-luna`）
2. `<genre>`: 必须是 `werewolf` / `billionaire` / `revenge` / `vampire` 之一
3. `<logline>`: 中文一句话核心冲突

## 执行步骤

### 1. 校验
- series_id 必须不存在（`ls series/<id>` 应该报错）
- genre 必须在白名单
- logline 必须 < 50 字

如果已存在，停下来报告，**不要覆盖**。

### 2. 创建目录
```bash
mkdir -p series/<id>/{characters,episodes}
```

### 3. 读模板
读 `reference/bible-template.md` 和 `reference/beat-sheets.md` 里对应 genre 的章节。

### 4. 生成 bible.md
基于 logline + genre 模板，写 `series/<id>/bible.md`，包含：
- 一句话 logline（中 + 英）
- 题材标签
- 世界观规则（5-10 条）
- 长期 arc（80-120 集的主线走向）
- 核心冲突（女主想要什么 / 谁阻止她 / 代价是什么）
- 视觉基调（参考 style-guide.md）

**不要瞎编人设和具体剧情**，让用户填。

### 5. 生成 outline.md 骨架
```markdown
# <series id> Outline

## Arc 1: 觉醒 (Ep 1-10)
- Ep 1: <一句话>
- Ep 2: <一句话>
...

## Arc 2: 复仇启动 (Ep 11-25)
...
```
只填到 Arc 标题，每个 Arc 留 10-15 个空 ep 占位。

### 6. 生成 characters/ 模板
为 genre 创建 2-3 个占位人设卡：
- `protagonist.md`（女主）
- `antagonist.md`（主反派）
- `love-interest.md`（爱情线男主，如果 genre 是 romance）

每个用 `reference/character-template.md` 的格式（如果不存在就用以下结构）：

```markdown
# <Character Name>

## Logline
<一句话角色定位>

## Visual Lock (即梦 prompt 用,必须详细)
<外貌的精确描述,每个细节都要锁死:发型、发色、眼睛颜色、肤色、身材、年龄感、表情常态>

## Personality
- <3-5 条核心性格>

## Backstory
<300 字以内,只写和主线相关的过去>

## Arc
<这个角色 80 集会经历什么变化>

## Voice (ElevenLabs)
- voice_id: <未定>
- emotion_default: <冷静 / 激昂 / 慵懒>
```

### 7. 写 README 提示用户下一步
在 `series/<id>/README.md` 写：
```
新 series 创建完成。下一步：
1. 填 bible.md 的"世界观规则"段（人工，必须）
2. 填 characters/*.md 的 Visual Lock 段（人工，必须，决定全集角色一致性）
3. 填 outline.md 的前 10 集 logline（可让 Claude 协助）
4. 运行 /new-episode <series_id> 1 <ep_logline> 开始第一集
```

## 输出后

停下来报告：
- 创建了哪些文件
- 哪 3 个文件**必须人工填**才能开始
- 推荐用户先填 `characters/protagonist.md` 的 Visual Lock（这是后续所有出图的命脉）

**不要**自动调用 /new-episode。
