# 2026-09-22 — 上位机必须区分目标状态与实际显示状态

[English](2026-09-22-host-device-state-contract.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-22**，America/Chicago（UTC−05:00）。日期依据：S12来自带9月22日日期的执行工作区，范围说明明确区分虚拟验证与硬件验收；不补造个人实现的具体时间。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Interface decision / synthetic contract evidence**（含义见月度索引）。

## 目标与背景

只提取影响硬件的上位机约束。三个实体槽编号0–2；绑定使用稳定项目标识及binding generation，避免旧响应作用于新插入卡片／项目。

## 推理与接口决定

**图 IF-1：回溯绘制的证据分离。**

```mermaid
flowchart LR
  Desired[主机请求目标颜色] --> Ack[设备接受命令]
  Ack --> Motion[电机尝试转换]
  Motion --> Observed[设备报告回零与有效观察]
```

命令确认不证明机械动作完成。断线或断电后保留的翻片不一定反映当前软件状态；未回零、断线、过期状态应表达为unknown／invalid，不添加第六种物理颜色。黄色警告仅在能确认显示位置有效时使用，否则颜色可为null，旧报告只保留为历史。

颜色仍为红错误、蓝等待、黄警告、绿运行、白空闲。协议需包含重连、启动回零、状态年龄和故障，不能仅发送“转电机”。

## 实际完成与验证

留存主机契约定义了目标／报告与generation边界，验证环境是synthetic／virtual，没有证明原生USB、实体标签、机械动作或云端上下文全链路成功。本条是团队软件接口工作对硬件的影响，不声称本Notebook实现了固件。

## 未决与下一步

与固件负责人共同确认序列化及错误行为，测试旧ACK、换卡、复位、断线和回零失败。后续单Hall方案会限制哪些状态能称为真实位置观察。

## 来源

- [S12](sources/2026-09-22-host-interface-contract.md.txt) — dated host contract; see its scope and reported/desired-state definitions.
