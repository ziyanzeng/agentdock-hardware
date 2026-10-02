# 2026-09-28 — 外置电机驱动、正确线宽与方形测试点

[English](2026-09-28-external-motors-widths-and-testpoints.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-28**，America/Chicago（UTC−05:00）。日期依据：Git 881c96c于17:04记录综合修改；依据用户实物照片和讨论。照片可核对引脚标记，但不是电机参数实测。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Decision / implemented CAD changes / photo interpretation**（含义见月度索引）。

## 目标与背景

按已经买到的步进电机与配套外置驱动板修正主板装配边界，避免把驱动IC重复放在主板。

## 决定与实际修改

真实ULN2003AN模块带四路输入及单独电源端子。主板移除重复驱动IC，每槽使用Tom确认的1×6、2.54mm排针，另一端线束分接控制和电源。

**表 MOT-3：主板接头约定。**

| 引脚 | 信号 |
|---:|---|
| 1–4 | IN1–IN4，MCU相位控制 |
| 5 | 5V_MOTOR，当时开关源头待补 |
| 6 | GND公共回路 |

电机五线插头仍接驱动板，ULN2003未用通道不是额外相位。相序和绕组电阻仍需实物检查／测量。

供电干线1mm，MCU局部供电0.5mm，数据／控制0.25mm，细脚出线例外需记录。USB VBUS是电源，D+/D−及CC是信号，不能因为同出USB就全部加宽到1mm。六个测试点改为4×4mm方形裸铜，不采购独立元件，也不印焊膏。

课程USB4085-GF-A使用现有KiCad封装，取消重复自建USB文件；型号确认与库存、允许取电量分别核实。

## 结果、限制与下一步

提交记录了接口、线宽、测试点修改，不证明电机通电、电源保护完整或接头电流能力。后续接受的两项USB丝印警告应保留可见。下一步按三台同时动作核算，并判断断电保持需要什么机械结构。

## 来源

- [External-driver review](https://github.com/ziyanzeng/agentdock-hardware/blob/881c96c238193a980a58bf9481539dc290cbb5d6/docs/motor-interface.md).
- [Width/test-pad change record](https://github.com/ziyanzeng/agentdock-hardware/blob/881c96c238193a980a58bf9481539dc290cbb5d6/docs/routing-widths.md).
- [S14](sources/2026-09-11-cad-symbol-excerpt.txt) — course footprint reference.
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
