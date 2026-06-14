# EP01 STATE

**标题**：168 Men vs. an Empire: The Afternoon That Ended the Inca
**知识点**：直接优势（钢铁/马/枪/文字）让 168 人击垮印加，但真正的杀手是病菌
**风格**：C — flat screenprint / risograph，3 色（deep teal / ochre / cream）
**时长估计**：~8 分钟（478s，26 scenes）

## 进度
- [x] Step A/B/C 系列规划（见 ../../series-plan.md）
- [x] 第一步：结构化脚本（script.json，旁白已定稿）
- [x] 旁白录音稿（narration.md）
- [ ] **等用户审旁白 / 录音** ← 当前卡点
- [ ] 第二步（用户）：AI 配音，拿到逐段时间戳
- [ ] 第三步（Claude）：按时间戳拆图 + 调 CLI 出图 → images/scene_NN.png
- [ ] 第四步（用户）：剪辑对齐导出

## 待确认
1. 旁白文案是否定稿（这是录音前最后一次改的机会）
2. 频道名仍 [待定]
3. 出图工具：用 scripts/jimeng_image.py？还是先各出 1 张样图验证 Style C

## 备注
- prompt 已按 Style C + 避坑清单写好，见 script.json 的 prompt_en
- 拿到时间戳后，部分长 scene（如 22/26）可能需要拆成 2 张图，到时再定
