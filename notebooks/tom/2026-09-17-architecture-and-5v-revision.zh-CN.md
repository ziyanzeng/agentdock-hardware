# 2026-09-17 — 七个子系统边界与回归5V USB供电

[English](2026-09-17-architecture-and-5v-revision.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-17**，America/Chicago（UTC−05:00）。日期依据：S04/S05正文带日期，S06的5V修订保存于9月17日；Word核心属性可能沿用9月14日模板日期，不能当成该版本实际完成时间。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Proposal / rejected alternative / design decision**（含义见月度索引）。

## 目标与背景

统一上位机、硬件、机械和供电的proposal。器件研究曾考虑12V双极电机，与单线桌面外设方向冲突。

## 备选与决定

S05研究NEMA17／Adafruit324、A4988或TMC2209 STEP/DIR、STM32L476RG与ST读卡前端，均为候选并非采购。同日5V修订恢复单个合格电脑USB-C口同时传数据和供电，不用12V适配器或升压。参考电机改为TS-24BYJ48A-25五线减速单极电机，因此需要四相低边控制，不能直接沿用双极驱动拓扑。

**表 SYS-2：逻辑职责，不是七块独立PCB。**

| 编号 | 职责 |
|---|---|
| S1–S3 | ASM状态、主机适配／checkpoint、授权及上下文引用 |
| S4 | NFC读写与实体槽位关联 |
| S5 | MCU USB、时序、传感及执行 |
| S6 | 固定卡槽与独立翻页机构 |
| S7 | USB取电判定、受保护5V和3.3V逻辑 |

显示语义收敛为红色错误、蓝色等待、黄色警告、绿色运行、白色空闲；4–5米可见和转换时间是目标，不是观察结果。

## 实际完成与验证

留下架构说明、器件对比和修订proposal，能证明研究与否决过程，不能证明五态机构已制成或电脑已允许3A。此时120Ω±10%、1:25参考电机参数不能直接套用后来实际购买的28BYJ48。

## 未决与下一步

继续确认引脚预算、标签容量／库支持、带载力矩和回零。坚持5V电压范围，同时单独证明实际端口允许的电流。9月18日记录继续量化MCU及电机预算。

## 来源

- [S04](sources/2026-09-17-architecture-review.md.txt) — architecture review.
- [S05](sources/2026-09-17-component-options.md.txt) — superseded 12 V candidate report; its later warning banner is not an earlier decision timestamp.
- [S06](sources/2026-09-17-5v-proposal.txt) — 5 V revision text with DOCX metadata in the source ledger.
