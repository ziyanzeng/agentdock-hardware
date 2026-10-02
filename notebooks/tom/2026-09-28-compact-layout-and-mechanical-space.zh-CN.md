# 2026-09-28 — 紧凑器件编组与尚未定稿的整机空间

[English](2026-09-28-compact-layout-and-mechanical-space.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-28**，America/Chicago（UTC−05:00）。日期依据：a458138于20:56记录整合后的布局改进；各截图审阅的具体时刻不单列为已完成实验会话。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Implemented layout / visual review / mechanical requirements**（含义见月度索引）。

## 目标与背景

回应Tom视觉审阅：电阻长列浪费面积，左侧布线拥挤／疑似越界，中部空间利用不足，影响接线及后续电源预留。

## 修改与理由

12个电机下拉R3–R14改为三行四列，每路一组；经允许局部重布MCU出线，保留既有引脚。去耦仍需贴近对应供电脚，不能只为视觉对称挪到空白区。

D1–D4最初按学校3mm直插LED候选建模，用户对照课程板后确认小方块为0805 LED，决定改贴片以适应焊膏和紧凑布局，当时准确采购料号仍未定。LED属于二极管，但不能靠D位号判断机械封装。

## 整机约束

固定卡槽和独立转鼓还需要外置天线、电机／驱动、Hall支架、线束弯折和装配空间。旧R1摆件STEP只是占位参考，不是经过验证的外壳或运动机构。中部保留电源区域有意义，但预留框不等于电源已实现。

## 验证与限制

Git和CAD图证明布局调整，没有实物壳体、准确模组模型、全行程无碰撞、力矩或打印配合验收。走线可减少无意义转折，但需保持间距、回流、网络和线宽政策。

## 决定与下一步

保留功能编组，预留实际电源及接头空间；局部重布后核验USB／电机网络。量取模组及线束后再定外壳，不为布板方便将读卡器和Hall感应位置强行搬上主板。

## 来源

- [Integrated layout and simple-peripheral changes](https://github.com/ziyanzeng/agentdock-hardware/blob/a458138282cfbcde03211dcec3f58e51880bc712/docs/sensor-implementation.md).
- [Mechanical envelope status at the time](https://github.com/ziyanzeng/agentdock-hardware/blob/a458138282cfbcde03211dcec3f58e51880bc712/mechanical/README.md).
- [S10](sources/2026-09-28-meeting-agenda.md.txt) — proposed mechanical review questions.
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
