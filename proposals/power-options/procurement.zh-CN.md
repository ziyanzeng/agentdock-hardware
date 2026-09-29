# 新增候选元件与采购渠道

[English](procurement.md) · [A 逐位号 BOM](option-a-buck/BOM.zh-CN.md) · [B 逐位号 BOM](option-b-ldo/BOM.zh-CN.md)

数量均为**一块主板（A／B）**。所有新增项均为候选、未购买、未预留。以下单价为美元单件价，库存来自 2026-09-28／29 查看网页时的记录，有些是缓存，**不是实时有效报价**。下单前重新检查完整后缀、剪带、交期、库存；未知价格保留空值。

| 位号 | A／B 数量 | 候选料号／渠道 | 封装／规格 | 单价 USD | 核对状态 | 官方资料 |
|---|---|---|---|---|---|---|
| U5 | 1 / 1 | [TPS259470LRPWR](https://www.digikey.com/en/products/detail/texas-instruments/TPS259470LRPWR/14124014) | 2×2 mm RPW-10 | 1.72 | DigiKey 观察值 1,302 | [厂家](https://www.ti.com/lit/ds/symlink/tps25947.pdf) |
| U6 A | 1 / 0 | [AP63203WU-7](https://www.mouser.com/en/ProductDetail/Diodes-Incorporated/AP63203WU-7?qs=u16ybLDytRZ1JqxbuLkMJw%3D%3D) | TSOT-23-6 | 0.89 | Mouser 观察值 16,885；DigiKey 当时 0 | [厂家](https://www.diodes.com/assets/Datasheets/AP63200-AP63201-AP63203-AP63205.pdf) |
| U6 B | 0 / 1 | [LDL1117S33R](https://www.digikey.com/en/products/detail/stmicroelectronics/LDL1117S33R/7102071) | SOT-223, tab=OUT | 0.41 | DigiKey 观察值超过 73,000 | [厂家](https://www.st.com/resource/en/datasheet/ldl1117.pdf) |
| U7 | 1 / 1 | [TPS2553DBVR-1](https://www.digikey.com/en/products/detail/texas-instruments/TPS2553DBVR-1/2047901) | SOT-23-6 | 1.13 | DigiKey 观察值 5,243 | [厂家](https://www.ti.com/lit/ds/symlink/tps2553.pdf) |
| U8 | 1 / 1 | [TPS22918DBVT](https://www.ti.com/product/TPS22918/part-details/TPS22918DBVT) | SOT-23-6 | 1.26 | DBVT 替代包装条目观察值 4,821；DBVR 当时 0 | [厂家](https://www.ti.com/lit/ds/symlink/tps22918.pdf) |
| U9–U12 | 4 / 4 | [TPD2E2U06DCKR](https://www.digikey.com/en/products/detail/texas-instruments/TPD2E2U06DCKR/11502208) | SC70-3 | 0.60 | DigiKey 观察值 17，库存少须重查 | [厂家](https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf) |
| U13 | 1 / 1 | [SN74LVC1G17DBVT](https://www.ti.com/product/SN74LVC1G17/part-details/SN74LVC1G17DBVT) | SOT-23-5 | — | 授权直营渠道库存／价格未确认；不把 marketplace 当直营库存 | [厂家](https://www.ti.com/lit/ds/symlink/sn74lvc1g17.pdf) |
| L1 A | 1 / 0 | [SRP4020TA-4R7M](https://www.digikey.com/en/products/detail/bourns-inc/SRP4020TA-4R7M/4901006) | 4.45×4.06 mm body | 1.07 | DigiKey 观察值 15,127 | [厂家](https://www.bourns.com/pdfs/SRP4020TA.pdf) |
| D5 | 1 / 1 | [SMF6.0A-T13](https://www.digikey.com/en/products/detail/littelfuse-inc/SMF6-0A-T13/5235578) | SOD-123F | 0.53 | DigiKey 观察值 13,686 | [厂家](https://www.littelfuse.com/assetdocs/tvs-diodes-smf-datasheet?assetguid=7eb8a5b6-bdd0-4561-8f19-0c3cc6f9b2af) |
| C24 | 1 / 1 | [EEE-FK1A221P](https://www.digikey.com/en/products/detail/panasonic-industry/EEE-FK1A221P/766151) | 8×6.2 mm SMD electrolytic | — | 找到供应商链接，精确 SKU 直接报价仍未确认 | [厂家](https://industrial.panasonic.com/cdbs/www-data/pdf/RDE0000/ABA0000C1181.pdf) |
| C19, C28 | 2 / 2 | [GRM31CR71C106KA12L](https://www.murata.com/en-us/products/capacitor/ceramiccapacitor) | 1206; 10uF 16V X7R | — | 具体供应商报价与 DC-bias 曲线待核 | [厂家](https://www.murata.com/-/media/webrenewal/tool/library/common-pdf/dynamic-model/component-list-d-mlcc-2504.ashx?cvid=20250523010405000000&la=en) |
| C21, C22 A; C21 B | 2 / 1 | [GRM32ER61C226KE20L](https://www.digikey.com/en/products/detail/murata-electronics/GRM32ER61C226KE20L/586553) | 1210; 22uF 16V X5R | — | 具体报价与有效电容验证待核 | [厂家](https://search.murata.co.jp/Ceramy/image/img/A01X/G101/ENG/GRM32ER61C226KE20-01.pdf) |

有价格的 IC／电感／TVS 部分小计：**A $9.00，B $7.45**。不含 U13、C24、所有陶瓷电容、电阻、运费、税、基线器件和备件，因此不是整板报价。TA 确认后再确定备件数量；每板四颗 ESD 已占观察到的 17 颗库存的一部分。

## 电阻与小电容

逐位号数值和封装见方案 BOM。电阻用 0805，阈值／限流／分压要求 ±1%，至少 0.125 W；功耗虽小，仍核额定电压与精度。普通上拉／下拉也可统一用 1%。小电容用 0805，满足标注的至少 16／25 V，除标 C0G 外用 X7R；定时／滤波件建议 ±10% 或更好。C17 在原始 VBUS 上，须 25 V 且适合该瞬态环境。不要把指定大容量 1206／1210 随意换成同标称容量的 0805。

普通 R/C 先查 [ECE 学校目录](https://my.ece.illinois.edu/storeroom/catalog.asp) 与实验室物料箱。目录里没有找到这些电源／保护／开关芯片的精确型号，但不能据此认定所有实验室都没有。精确库存、普通 R/C 完整料号和领取状态待确认；没有的话，选定方案后从 DigiKey／Mouser 购买匹配规格。已确认的学校 USB4085 渠道及已购 Hall／NFC／电机仍记录在基线 BOM。

## 库与资料下载

工程包含按 TI RPW 图绘制的 **TI_RPW0010A** 本地封装；A 另有 Bourns 电感封装。两者仍需独立核对焊盘／钢网，且没有已验证的器件实体 3D 模型。其余新增封装用 KiCad 10 标准库，USB 继续使用 CAD assignment 的原标准封装。

[来源清单](sources/manifest.json) 保存 PDF 下载状态与哈希。ST LDL1117、Littelfuse SMF、Murata 资料在线已查阅，但直接 PDF 下载失败或未完成，**未标记已下载**；另外八份 PDF 已保存。资料／库版权属于原作者，不作为操作指令或采购授权。
