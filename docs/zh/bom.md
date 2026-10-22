# 物料清单

[English](../../bom/README.md) · [中文](bom.md)

**当前入口（2026-10-21）：[Prototype 1尚缺物料、TA表单及其他渠道](../../bom/PROTOTYPE1_REMAINING.zh-CN.md)。**

1块LDO主板＋3块Hall探头，共113件焊装元件。4件此前报收、13件订单待收、96件仍需获取。学校部分全部未领，先向TA提交表单；其中30件仍是替代候选。

[BOM.xlsx](../../bom/BOM.xlsx) · [BOM中文](../../bom/BOM.zh-CN.xlsx) · [CSV](../../bom/BOM.csv) · [CSV中文](../../bom/BOM.zh-CN.csv) · [Order](../../bom/DIGIKEY_ORDER.md) · [School form](../../bom/request-form/AgentDock-Eshop-Request-2026-10-07.xlsx)

按稳定Cxx ID编辑catalog.json和zh-CN.json，然后运行`python3 tools/hw.py bom`。数量是装配用量；已购分摊价与历史供应商估价并存，空白价格为未知。采购、领料、候选评审与实测分开记录。原生CAD及发布快照不因采购更新而改变。
