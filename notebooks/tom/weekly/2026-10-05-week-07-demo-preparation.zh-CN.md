# 第 07 周 — 准备面包板演示与元件申请

[English](2026-10-05-week-07-demo-preparation.md) · [学期索引](README.zh-CN.md)

**期间：** 2026-10-05 – 2026-10-11 · **作者：** Ziyan Zeng（Tom）

**日期依据：** 以有日期的资料为锚点，持续工作按周概括。

## 目标

把已选方案转成可操作的单槽测试配置，同时补齐近期元件申请。设计评审关于硬件复杂度的反馈，也促使我研究更有实际用途的实体交互。

## 工作与工程思考

10 月 6 日核对 MyECE 草稿、学校申请模板和库存候选时，保留了元件的数值、公差、封装和介质要求，没有把外观相近的电容直接互换。学校表格副本完成四行、29 件的填写，但表格完成不等于已经收货。

我确认 Nucleo、RC522、电机与驱动、Hall、磁铁和一般实验材料已可用，翻页机构仍在制作。因此演示应先验证独立读卡和电机接口，再考虑带载翻页及回零。连接方案也区分 3.3 V 逻辑和 5 V 电机电源，并保持共地。

截至 10 月 11 日，固件仓库已有 Nucleo NFC 测试工程和分阶段诊断。我的工作侧重实验准备、诊断工具以及构建／测试记录整合；Achintya 的初始测试工程和构建修复保留独立归属。诊断应明确失败发生在初始化或通信的哪一步，而不是把所有错误都写成“没检测到卡”。

交互设计方面，根据评审反馈探索语音和实体控制等 HCI 功能；后续语音 PCB 的完成时间仍归入相应开发阶段。

## 结果与后续

本周明确了材料与测试路径，区分可用电子模块和未完成机械件。下一步把 NFC 存在检测连接到有边界的电机操作，改善面向操作者的诊断，并继续调整真实接头和维护空间所需的外壳结构。

## 资料

- [E-Shop request and breadboard readiness](../sources/semester-2026/session-2026-10-06-eshop-request-and-demo-readiness.md.txt)
- [School request candidate selection](../sources/semester-2026/session-2026-10-07-school-request-candidate-selection.md.txt)
- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
- [Dated design decisions and contribution statements](../sources/semester-2026/design-decisions.txt)
