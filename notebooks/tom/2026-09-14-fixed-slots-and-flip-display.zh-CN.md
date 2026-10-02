# 2026-09-14 — 固定 NFC 卡槽与独立翻页显示

[English](2026-09-14-fixed-slots-and-flip-display.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-14**，America/Chicago（UTC−05:00）。日期依据：S03 正文日期及本地创建／修改时间均为 9 月 14 日。其引用的更早讨论没有单独找回会议记录。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Proposal / design decision / calculation assumptions**（含义见月度索引）。

## 目标与背景

修订 proposal，让实体卡片绑定软件项目，并通过远处可见的机械显示表达状态。早期移动卡片的交互会增加读卡位置与机械空间的不确定性。

## 备选与推理

修订方向为卡片固定在槽内，每槽拥有独立翻页机构，使 NFC 对位不随显示动作变化。卡片只保存项目／上下文引用，完整历史及授权处理留在电脑；卡片不是访问凭证。

**图 SYS-1：回溯绘制的职责分离。**

```mermaid
flowchart LR
  Card[固定NFC卡片] --> Reader[该槽读卡器]
  Reader --> MCU[MCU与主机链路]
  Host[电脑上的项目状态] --> MCU
  MCU --> Motor[独立翻页机构]
```

当时仍比较 ESP32-S3、ST25R3916B／PN532 和标签容量。约400字节元数据、512字节串口帧是预算，需计入NDEF开销，并非实测协议能力。早期六页、2秒转换概念后来调整，不能当成最终要求。

## 实际完成与验证

形成了助手辅助的方案修订／研究说明及 Word proposal。5V/3A、2.4A连续规划和电机分配属于初步估算，没有力矩、三读卡器共存、标签回读或总电流实测。

## 决定、问题与下一步

保留固定卡槽和独立显示；继续确认状态数量、带载转换时间、回零、回差及翻片释放。缺失早期会议证据应标缺，候选不能写成已采购。后续以9月17–18日修订作为下一组可核查节点。

## 来源

- [S03](sources/2026-09-14-proposal-revision.md.txt) — dated proposal revision and alternatives.
- [S06](sources/2026-09-17-5v-proposal.txt) and [S07](sources/2026-09-18-proposal.txt) — later revisions, not evidence that those changes already existed on September 14.
