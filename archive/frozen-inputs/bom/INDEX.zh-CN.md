# 当前装配 BOM：从这里开始

[English](INDEX.md)

按**板名＋PCB 实际丝印位号**找元件。第一列直接写 C23、D1、U6、J12 等，已不再使用旧目录 C01–C66 的内部编号。

| 硬件版本 | GitHub 在线表 | Excel | 范围 |
|---|---|---|---|
| Prototype 1 / v0.1.0 | [装配 BOM](v0.1.0/README.zh-CN.md) | [BOM.xlsx](v0.1.0/BOM.xlsx) | 主板丝印 v0.1.0b＋三块 Hall 探头，113 件拟装元件 |
| Prototype 2 / v0.2.0 | [装配 BOM](v0.2.0/README.zh-CN.md) | [BOM.xlsx](v0.2.0/BOM.xlsx) | 主板 v0.2.0＋A v0.2.1a＋C v0.2.1b＋mic-a，258 件拟装元件 |

每份 Excel 包含 **PCB BOM（板上元件）**、**External（板外元件）**、**Procurement（采购）**、**Guide（说明）**。在 PCB BOM 中按板名和位号筛选。采购数量按型号仅计一次，不因同一型号用于多个焊位而重复。DNP 和测试点／安装孔的装配数量为零。

**C23 更正：**主板实际 C23 是 **1 µF、0805 贴片电容 C0805C105K3RACTU**。旧目录内部编号 C23 则指**外置 HLMP3301、5 mm 直插 LED**，通过旧主板 J12 连接。旧主板真正的 LED 位号是 **D1–D4，LTST-C170KGKT，0805 贴片**。不能再把旧目录编号与板上丝印直接对应。

历史资料完整保留：[348739 订单](order-348739.json)、[旧版缺件／TA 申请](PROTOTYPE1_REMAINING.zh-CN.md)，以及 `bom/` 根目录旧 `BOM.*`、catalog 和九月份装配快照。它们是**历史采购／目录视图**，焊接找件请使用上方两份新版表。[核对记录与旧编号映射](reference-audit/README.zh-CN.md)

学校部分全部未领，仍需向 TA 提表。348739 按 10 月 21 日的记录为已购待收；早期到货信息来自 10 月 6 日用户报收，没有重新盘点。P2 未记录新订单，也不自动占用 P1 库存；本表是装配毛需求，不能直接据此重复下单。

维护命令：`python3 tools/bom_versions.py`；只读检查加 `--check`。Excel 生成方式见[工具说明](../docs/zh/tools.md)。原生 CAD 与冻结的采购历史均作为输入保留。
