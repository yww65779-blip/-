# Character Card Template

复制到 `series/<id>/characters/<name>.md`。文件名用小写 + 短横线（`luna-hartford.md`），这个名字会被 shots.json 和 prompts 引用。

---

```markdown
# <Character Full Name>

## Logline
<一句话角色定位，例："被驱逐的 Omega，重生后觉醒为血月女王">

## Role
- Type: protagonist / antagonist / love-interest / supporting
- Arc role: <在 80 集里扮演什么功能>

---

## Visual Lock (即梦 prompt 命脉,必须极度详细)

**这一段会被原样复制到每张图的 prompt 里。改了它,全季角色就废了。**

```
<Name> 的外貌：

- 性别 / 年龄感：<例：女性，看起来 19-22 岁>
- 发型：<例：及腰直发，自然分缝，发梢微卷>
- 发色：<例：深栗色带焦糖挑染，发尾偏红>
- 眼睛：<例：杏仁形，深蓝灰色虹膜，瞳孔正常>
- 眉毛：<例：细长，自然弧度，颜色比头发略浅>
- 鼻子：<例：高挺，鼻梁笔直，鼻尖微翘>
- 嘴唇：<例：饱满，下唇略厚，自然玫粉色>
- 肤色：<例：冷调白皙，颈部略带红润>
- 身材：<例：身高 170，瘦削但不脆弱，肩线柔和>
- 标志性特征：<例：左眉骨上方有一道浅疤；右手腕戴银色月牙手链>
- 表情常态：<例：警惕中带倔强,很少笑>
- 气质关键词：<3-5 个: 倔强 / 优雅 / 危险 / 神秘 / 脆弱>
```

## Default Wardrobe (基础服装库,出图时从此抽)

| Scene 场景 | 服装描述 |
|---|---|
| 日常 | <例：米白针织毛衣 + 高腰深蓝牛仔裤 + 棕色短靴> |
| 仪式 | <例：深红丝绒长裙，露肩，金色腰链> |
| 战斗 | <例：黑色皮夹克 + 紧身裤 + 战靴，发束马尾> |
| 闺房 | <例：象牙白丝质睡裙，长度过膝> |

每个场景写成一段 prompt 可用的中文描述。

---

## Personality (3-5 条)

1. <核心特质 1>
2. <核心特质 2>
3. <核心特质 3>

## Speech Pattern

- 语气：<冷峻 / 温软 / 戏谑 / 试探>
- 口头禅：<给一个具体的短语,贯穿全季>
- 不说的话：<这个角色绝对不会说的词或语气>

---

## Backstory (300 字内)

<只写跟主线相关的过去，不要写完整传记>

## Arc (80 集内的变化)

- Start: <第 1 集时她是什么状态>
- Midpoint (~ Ep 40): <中点她变成什么样>
- End: <结尾她在哪里、和谁、什么状态>

## Relationships

- <角色 A>: <关系 + 当前张力>
- <角色 B>: ...

---

## Voice (ElevenLabs)

- voice_id: <去 https://elevenlabs.io/app/voice-library 试听后填,不要留"未定">
- model: eleven_multilingual_v2
- emotion_default: <calm / sultry / cold / tense>
- voice_settings:
  - stability: 0.45
  - similarity_boost: 0.75
  - style: 0.4

---

## Reference Image (可选,如果你想用工具自己锁参考)

- 参考图描述: <如果用 Midjourney 出一张参考图作为本角色"圣经",在这里写出图 prompt>
- ref_image_path: characters/_refs/<name>.png
```
