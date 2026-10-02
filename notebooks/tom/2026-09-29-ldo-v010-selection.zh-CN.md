# 2026-09-29 — 选定LDO并提升为v0.1.0

[English](2026-09-29-ldo-v010-selection.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-29**，America/Chicago（UTC−05:00）。日期依据：31328a9于芝加哥20:30提升设计；合并33f9a84显示9月30日09:32 +08:00，换算为芝加哥9月29日20:32。表面日期冲突来自时区。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Maintainer decision / release implementation / software verification**（含义见月度索引）。

## 目标与决定

审阅USB及NFC推理后，Tom确认最新LDO为v0.1.0，并授权PR合并；提升到标准`pcb/`入口，让协作者不再从多个option目录挑主板。

## 实际完成

从e58c9d9复制选定PCB及原始／易读原理图，几何、网络、电气内容不变，发布清单记录哈希。主板60×100mm、四铜层、117个封装（含四个仅PCB安装孔）；三个12×18mm Hall探头是独立小板／装配，不是主板上三个Hall器件。

七项旧电源缺失功能已画入。电机驱动与NFC读卡板仍外置，主板提供接口、缓冲、开关、检测、保护；发布不代表实现固件。

## 验证与限制

原生检查覆盖ERC、DRC／连通／parity、外框、独立引脚意图和探头。两项接受的USB丝印／板边警告保持可见，未靠排除隐藏。34条额外局部地线纳入有几何边界的例外，总计179项，铜线未改。仓库一致性、CAD检查、物理／制造验收分别看待。

持续≤0.2A LDO限制仍待真实负载温升验证。Mac许可、三电机、启动／漏电、模组偏置、RF共存、线束、叠层、装配仍未完成；版本标签是设计节点，不是批准制板。

## 下一步

按准确版本核对采购，再审制造规则及主板／探头两种交付。保护标签和发布哈希；后续改电路需新版本，10月清理只能改组织，不能悄悄改v0.1.0。

## 来源

- [Promotion record](https://github.com/ziyanzeng/agentdock-hardware/blob/31328a922acdc79c5336db08279f89a3631b54bd/releases/v0.1.0/README.md).
- [Immutable release manifest](https://github.com/ziyanzeng/agentdock-hardware/blob/33f9a84da829732c5e2d785affbf45659f0e3aff/releases/v0.1.0/manifest.json).
- [Ground exception audit](https://github.com/ziyanzeng/agentdock-hardware/blob/33f9a84da829732c5e2d785affbf45659f0e3aff/releases/v0.1.0/ground-escape-audit.json).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
