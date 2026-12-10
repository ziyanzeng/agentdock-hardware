# 第 14 周 — 继续软件与机械集成准备

[English](2026-11-23-week-14-integration-preparation.md) · [学期索引](README.zh-CN.md)

**期间：** 2026-11-23 – 2026-11-29 · **作者：** Ziyan Zeng（Tom）

**日期依据：** 持续开发中的近似阶段归档；日期说明见总索引。

## 目标

在持续软件和结构开发期间准备定制板 bring-up。本周属于 11 月 20 日电源排障与 11 月 30 日编程记录之间的近似阶段归档，依据我确认的“没有逐周笔记但一直持续开发”。

## 工作与工程思考

软件集成关注让单项操作可观测、有边界。bring-up 应从设备身份和被动状态开始，再检查允许负载开启的条件，分别识别 USB 连接、固件命令、执行器或读卡器问题。诊断界面需要显示失败阶段，并保存返回结果供后续比较。

机械主线是让单模块试件服务于真实演示：电机固定、页片运动、读卡器位置和线束维护相互影响。结构改进应留出插拔接头和维修 PCB 的空间，避免必须拆掉无关零件。F01 用于隔离机构本身，A05B 则代表更完整的外壳集成，二者用途不同。

编程准备的重点接口是 SWD：目标参考／选择、数据、时钟、地和复位应按连接器引脚与网络识别，不能仅凭线色判断。本阶段记录准备流程和设计重点；成功读取目标身份、备份 Flash 和 USB 枚举的具体结果仍归在 11 月 30 日。

## 结果与后续

持续工作将后续实验收敛到分阶段流程：恢复并检查电源、连接目标、保留原 Flash、写入已知镜像并验证，再查看被动 USB 状态，最后才启用负载。本周不新增电压读数或硬件测试完成声明；后续有日期的记录确定各步骤实际通过情况。

## 资料

- [R32-F01-P01 single-module validation printing](../sources/semester-2026/session-2026-11-19-r32-f01-single-plate.md.txt)
- [V1 power bring-up: low 3.3 V rail](../sources/semester-2026/session-2026-11-20-v1-power-bringup.md.txt)
- [V1 J-Link discovery and STM32CubeIDE preparation](../sources/semester-2026/session-2026-11-30-v1-jlink-preparation.md.txt)
- [Software behavior and recorded measurements](../sources/semester-2026/software-evidence.txt)
