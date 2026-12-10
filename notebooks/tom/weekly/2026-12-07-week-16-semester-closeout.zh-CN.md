# 第 16 周 — 核对学期设计与实际演示结果

[English](2026-12-07-week-16-semester-closeout.md) · [学期索引](README.zh-CN.md)

**期间：** 2026-12-07 – 2026-12-09 · **作者：** Ziyan Zeng（Tom）

**日期依据：** 以有日期的资料为锚点，持续工作按周概括。

## 目标

将 PCB、电脑端／调试软件、机械 CAD 适配、打印和集成工作整理成连贯的学期记录。截止到 12 月 9 日，不包含之后的交付或提交声明。

## 工作与工程思考

我梳理了原三槽 proposal、后期语音／控制 CAD 和 PCB，以及单通道 V1 演示的区别。实际演示主板是 V0.1.0b，而 R31／SP2 主板与语音控制扩展属于后期数字设计；不能用后期整机渲染图证明所有功能已经装配。

软件同样有多条实现路线。ASM 包含继承的应用基础和新增运行时／状态／上下文工作，虚拟设备与本地同步测试有各自范围。最终原生会话演示使用独立 V1 控制台、ADS1 UUID、生命周期 hooks 和 USB CDC 上的 JSON 命令。卡片选择身份，并没有转移完整运行中的 agent 进程或上下文载荷。

已有生命周期日志可以说明时序：九条带运动的成功记录，从主机状态时间戳到电机任务完成约 2.460–8.665 秒，平均 6.113 秒。它们是筛选出的成功样本，不是可靠率或视觉稳定时间；无运动同步记录不计入运动次数。

个人贡献按实际工作整理：PCB、ASM／调试工具、CAD 适配及 3D 打印属于已确认范围，同时保留协作固件和第三方机构来源。早期预算工时不是实际工时表，采购申请和报价也不等于最终支付金额。

## 结果与后续

本周将设计选择、实现文件和观察结果组织成可追溯的学期记录，并通过周 notebook 连接原详细条目。后续工程重点包括可靠多通道 NFC／运动、自动原点恢复或经验证的人工流程、语音控制实物集成及更完整的重复性测试。报告提交和队友验收仍是独立事项。

## 资料

- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
- [Software behavior and recorded measurements](../sources/semester-2026/software-evidence.txt)
- [Dated design decisions and contribution statements](../sources/semester-2026/design-decisions.txt)
- [Recorded V1 command log](../sources/semester-2026/v1-commands.jsonl)
