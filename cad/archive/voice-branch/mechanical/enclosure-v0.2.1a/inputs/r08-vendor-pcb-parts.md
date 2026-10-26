# AD-MDD-001 / R08 — Manufacturer headers and capacitor

2026-10-25 · Review addendum · English canonical / 中文对照

R08 preserves the R05 compact mechanism and R07 connector placement. The front reading leaf remains **4 mm above the lid in all three slots**, the mechanism extends **75 mm above the 71 mm base/lid**, and each NFC card exposes **12 mm**. No electrical BOM, PCB layout or procurement status changes.

## Source and placement record

| BOM MPN | Fitted references | Model evidence |
|---|---|---|
| 61300511121 | Main J1 | Würth manufacturer STEP, revision 1 |
| 61300611121 | Main J3/J4/J5 | Würth manufacturer STEP, revision 1 |
| 61300811121 | Main J6/J7/J8 | Würth manufacturer STEP, revision 1 |
| 61300311121 | Voice J2/J3/J4; probe 1/2/3 J1 | Würth manufacturer STEP, revision 1 |
| 61300211121 | Voice J5/J6/J7 | Würth manufacturer STEP, revision 1 |
| EEE-FK1A221P | Main C24 | Panasonic size-code-E model explicitly linked by the exact part page; shared package reference, not a unique MPN-labelled model |

Manufacturer product URLs, download URLs, retrieval date and SHA-256 are retained beside each file in `cad/vendor/*.source.json`. The 16 fitted headers comprise 71 separate metal pins and 16 plastic housings. Four capacitor bodies bring the new body total to 91. DNP Voice J8 remains unpopulated. Eighteen superseded generic occurrences are hidden, and prior native archives remain intact.

All vendor bodies use rigid transforms at 1:1 scale. Native PCB hashes are checked before placement. Header source +Y is height; the housing underside at source Y=−1.27 is the seating datum. Pin 1 and the 2.54 mm row pitch are aligned to the native footprint coordinates. The three probe headers retain their vertical-board orientation; their pins extend horizontally. The capacitor source +Y is height, with the lead contact plane at Y=0; its terminal axis follows Main C24. The source does not encode an independently qualified electrical polarity assignment.

## Space consequences

| Envelope | Nominal value |
|---|---:|
| Header housing above PCB component surface | 2.54 mm |
| Header tip above PCB component surface | 8.54 mm |
| Header solder tail below component surface | 3.00 mm |
| Tail projection beyond a 1.60 mm PCB | 1.40 mm |
| Main header lowest tail Z / gap to flat inner floor Z=3 | 8.60 / 5.60 mm |
| Voice header lowest tail Z / gap to flat inner floor Z=3 | 10.60 / 7.60 mm |
| Capacitor maximum height in source model | 6.201 mm |

These are CAD nominal envelopes, without solder fillets, actual lead variation, mating housings, wire bends or tool approach. They do not close the full harness/assembly requirement. The existing PCB support heights remain geometrically compatible in the checked static pose.

## Verification

[Reopened archive evidence](../cad/fusion/r08-reopen-qa.json) records:

- 91 new bodies checked against 1402 other visible bodies, including their own PCBs and holes: no reported intersections over 0.005 mm³ and no check errors.
- All 71 pin centerlines align laterally with their footprint-derived targets within 0.000001 mm numerical tolerance. This is CAD positioning precision, not manufacturing tolerance.
- Two 0.113097 mm³ intersections occur entirely inside the capacitor, between each terminal and the can. Repeating the check on the untransformed manufacturer STEP produces the same two volumes. They are preserved source geometry; no change was made to the model to suppress them.
- 72 visible leaves, three 4 mm front gaps and three 12 mm NFC exposures survive archive reopening.
- Native Fusion and STEP exports succeed; the saved cloud document is identified in [save evidence](../cad/fusion/r08-active-document.json).

R08 is still a direct B-Rep review assembly. The complete mechanism, latch, optical/acoustic interfaces and harness scope remain unfinished as recorded in the [completion audit](../cad/evidence/r08-completion-audit.json). The R07 Type A FFC pin-order issue remains open. No manufacturing or physical acceptance is claimed.

---

# AD-MDD-001 / R08 — 厂家排针与电容模型

R08 保持 R05 紧凑机构及 R07 连接器位置：三槽正面翻片下缘均距上盖 **4 mm**，机构外露 **75 mm**，底座加上盖 **71 mm**，NFC 卡片外露 **12 mm**。电气 BOM、PCB 和采购状态均未改动。

上表列出准确料号与位号。五种 Würth 排针均使用厂家 revision 1 STEP，共 16 组、71 根独立金属针及 16 个绝缘座。Main C24 使用准确型号页面明确提供的 Panasonic E 尺寸共用模型，包含四个实体；不能称为该 MPN 专属模型。新增共 91 个实体，原来 18 个通用模型实例隐藏保留，Voice J8 为 DNP，不添加。源文件旁保存下载地址、产品页面、日期和哈希。

导入均为 **1:1 刚性变换**。先核对 PCB 文件哈希，再依据原生位号坐标、旋转、贴板面和 2.54 mm 间距定位。三块 Hall 探头板仍竖直安装，排针沿水平方向伸出。电容按焊脚接触平面贴板，源模型自身不能作为正负极核验依据。

上表尺寸同时适用于中文版：排针绝缘座高 2.54 mm，针尖距元件面 8.54 mm，焊脚向下 3.00 mm，即超出 1.60 mm 板底 1.40 mm。主板、Voice 焊脚最低分别 Z=8.60/10.60，距 Z=3 平底面分别 5.60/7.60 mm。电容模型最大高 6.201 mm。这些是名义 CAD 包络，尚不含焊锡、制造偏差、配对母座、线弯和工具空间；不能当作完整线束装配验收。

重新打开原生档案后，91 个新增实体对其余 1402 个可见实体（包含其自身 PCB 孔）未报告超过 0.005 mm³ 的交叠，检查无错误。71 根针的横向中心位置误差均低于 0.000001 mm；此数值只表示数值定位精度，不是制造公差。电容内部两处端子/壳体交叠各约 0.113097 mm³，与未经变换的厂家源文件一致，保留源几何且没有为消除报告修改模型。

72 片翻片、三处 4 mm 下缘间隙及三处 12 mm NFC 外露均复核通过；原生与 STEP 导出成功，保存状态见上列证据。本轮仍为直接实体评审总成；完整翻页释放、锁止、声光接口、全线束以及 R07 Type A FFC 引脚反序问题仍未闭合，不代表制造或实物验收。
