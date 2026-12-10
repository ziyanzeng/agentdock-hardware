# 第 15 周 — V1 上电调试与原生会话状态联动

[English](2026-11-30-week-15-v1-and-native-sessions.md) · [学期索引](README.zh-CN.md)

**期间：** 2026-11-30 – 2026-12-06 · **作者：** Ziyan Zeng（Tom）

**日期依据：** 以有日期的资料为锚点，持续工作按周概括。

## 目标

从独立模块和数字设计推进到定制 V1 主板上的单通道演示。本周涉及电源／调试连接、NFC 与电机诊断、主机集成和原生会话状态。

## 工作与工程思考

11 月 30 日报告 U5 焊点修复、电源恢复后，使用连接的 J-Link 识别 STM32G431、备份原 Flash、写入已检查镜像，并独立核对 HEX 定义字节。USB 枚举成功，但被动自检仍报告 VBUS 数字输入失败，因此编程成功与互锁排障分开处理。

12 月 1–2 日结果有成功也有失败。带载电机以名义 5 ms 间隔发出 2,048 步，记录约 10.62 秒，并观察到页片运动；一张 Classic 兼容卡的块 4、5 完成备份、写入、读回和恢复。之后集成与基线重刷仍出现 NFC 初始化失败，所以独立读写成功不能证明 ASM 路线可靠。

Hall 排查未解决后，我将演示收敛为人工对齐零位和正向增量计数。主机位置只是已发步数估计，没有 Hall 修正。ASM V1 适配器使用 ADP1 项目记录，最终独立控制台使用 ADS1 会话记录，不能把后者成功倒推成前者已经验证。

最终控制台的 ADS1 为 32 字节：四字节标识、16 字节会话 UUID、八字节保留零及 CRC32。名称保存在主机注册表，写卡前按 UID 备份，写入后独立读回。GUI 与 agent 操作共用串行化 USB 连接。

原生生命周期映射为运行 2、等待输入 4、停止 0。状态归约器在 turn 停止时保留未回答输入，忽略过期 turn 事件，并缓存未选中会话而不让它们驱动当前电机。普通文字问题需要明确 waiting-text 信号，不是 hook 自动理解问题内容。软件可以注册三个会话，物理演示仍是 NFC1／Motor1。

## 结果与后续

本周完成单通道卡片／会话演示并留下实际限制。日志支持软件状态到电机任务完成，不等于三槽验收、自动回零、云上下文迁移或独立角度精度测量。下一步整理演示行为和未完成工作，用于展示与最终报告。

## 资料

- [V1 J-Link discovery and STM32CubeIDE preparation](../sources/semester-2026/session-2026-11-30-v1-jlink-preparation.md.txt)
- [V1 live terminal diagnostic demo](../sources/semester-2026/session-2026-12-01-v1-terminal-demo.md.txt)
- [Software behavior and recorded measurements](../sources/semester-2026/software-evidence.txt)
- [ADS1 codec source](../sources/semester-2026/v1-session-card.py.txt)
- [Lifecycle state reducer source](../sources/semester-2026/v1-lifecycle.py.txt)
- [Recorded V1 command log](../sources/semester-2026/v1-commands.jsonl)
- [Dated design decisions and contribution statements](../sources/semester-2026/design-decisions.txt)
