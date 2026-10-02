# BOM 物料清单

[English](../../bom/README.md) · **[DigiKey 下单清单](../../bom/DIGIKEY_ORDER.zh-CN.md)** · [单套订单 CSV](../../bom/DIGIKEY_ORDER.csv)

当前采购覆盖 **1 块 v0.1.0 LDO 主板 + 3 块 Hall 探头，不加备件**。2026-09-30 按原生原理图及用户订单更新。先看下单清单，其中区分 DigiKey 待购、学校领料/缺货备选、已购库存及未定线束/机械材料。

| 资料 | 用途 |
|---|---|
| [英文 Excel](../../bom/BOM.xlsx) / [CSV](../../bom/BOM.csv) | 完整器件、采购、成本及资料记录 |
| [中文 Excel](../../bom/BOM.zh-CN.xlsx) / [CSV](../../bom/BOM.zh-CN.csv) | 同一套 ID 与数量，方便快速核对 |
| [中文下单清单](../../bom/DIGIKEY_ORDER.zh-CN.md) / [英文](../../bom/DIGIKEY_ORDER.md) | MyECE 所需准确链接与数量，尚未提交订单 |
| [学校缺货备选 CSV](../../bom/DIGIKEY_SCHOOL_FALLBACK.csv) | 仅补购学校无法按规格提供的数量 |
| [目录数据](../../bom/catalog.json) + [中文字段](../../bom/zh-CN.json) | 可编辑数据源；Cxx 是目录编号，不是原理图位号 |
| [采购快照](../../bom/procurement-v0.1.0.json) | 按料号合并数量、供应商查询、已购数量及原生文件哈希 |
| [发布装配快照](../../bom/assembly-v0.1.0.zh-CN.md) | 保持版本历史；通用件完整料号由当前采购 BOM 补充 |

主板 113 个封装位置及三块探头共 9 个位置均恰好计入一次。主板六个测试点为铜特征，C12–C14 为 DNP；实际装配主板 104 件 + 探头共 9 件。主板 60×100mm，探头 12×18mm，原生 CAD 未修改。

已购五组电机/驱动、三块 RC522、两颗 G431RBT6、五颗 Hall、十颗 Radial Magnets 9098 及一块 NUCLEO-G431KB。截图接收栏为零，已购与到货分开记录。KB 开发板属于独立设备。USB4085 沿用用户确认的学校渠道，领取待记录。

学校通用贴片 R/C 分类不能证明准确数值/封装/额定值库存；学校直插 LED 不适配板上 0805 封装。此次 LED/排针完整料号是对现有通用封装的采购匹配；线束长度/端子及机械紧固件仍待定。

Excel 数量是**装配用量**。分摊小计混合已购分摊及供应商估价，不是本次 DigiKey 新订单金额，也不是完整预算。空白价格为未知，选型、采购、资料及实测验证状态相互独立。

按稳定 ID 同时修改两种语言数据源，再运行 `python3 tools/hw.py bom`。采购变化后也要同步采购快照及 Markdown/CSV 下单表。除非制作新版本，不改绑定发布版本的装配快照。最后运行 `python3 tools/hw.py check`。
