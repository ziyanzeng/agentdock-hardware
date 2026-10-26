# R07 compact assembly and exact FFC connectors / 紧凑总装与准确 FFC 连接器

2026-10-25 · Mechanical review revision R07 · Formal Rev 0.1 Word/PDF documents remain historical.

## Preserved compact geometry / 保留的紧凑尺寸

| Item / 项目 | Value / 数值 |
|---|---|
| Lid top / 上盖顶面 | Z = 71 mm |
| Front reading-leaf lower edge / 正面阅读翻牌下缘 | Z = 75 mm; **4 mm gap / 间隙** |
| Exposed mechanism / 上盖以上机构 | **75 mm**; top Z = 146 mm |
| Base + lid / 底座与上盖总成 | 71 mm |
| Desk-to-top including feet / 含脚垫桌面至顶部 | 148 mm |
| Individual leaf / 单张翻片 | 82 × 30 × 0.5 mm; 24 per slot / 每槽 24 片 |
| NFC card / NFC 卡套 | 42 × 45 × 4 mm; **12 mm exposed / 露出** |
| Drum, motor, idler axis height / 鼓轴、电机轴、中间轴高度 | Z = 106.432 / 55.003 / 68.273 mm |
| Gears / 齿轮 | m1, 20/24/60 teeth / 齿; center distances / 轴距 22/42 mm; 3:1 reduction / 减速 |

These dimensions implement the user's priority: preserve the compact mechanism while lowering the visible leaves toward the lid. The two reading leaves occupy approximately 60 mm vertically before hinge, rounded-edge and occlusion deductions. NFC exposure can still obscure about 8 mm of the central lower leaf in a straight front projection. Lowering exposure further would trade against grip and label area; no additional unreviewed reduction is made here.

这些尺寸落实“整机不显著增高、翻牌贴近上盖”的方向。上下阅读翻片合计约 60 mm 高，实际显示面积还需扣除铰接、圆角及遮挡。NFC 卡套正面投影仍可能遮住下片中央约 8 mm；继续降低会影响握持和标签面积，本轮保留 12 mm 露出。

## Manufacturer geometry / 厂家实体

Four exact Hirose STEP instances replace twelve generic native-package bodies: Main J13 and Voice A J1 are FH12-30S-0.5SH(55); Voice A J9 and MIC-A J1 are FH12-10S-0.5SH(55). The original package bodies are hidden and retained. No board, footprint, pin, net or BOM was modified.

四个准确型号 Hirose STEP 已替换板上十二个通用封装实体：主板 J13 与 Voice A J1 为 30 针，Voice A J9 与 MIC-A J1 为 10 针。原通用实体隐藏保留，板框、封装、电气引脚、网络及 BOM 未变。

The placement uses the source solder-foot plane, 0.5 mm contact pitch and entry direction, with no scaling. [Datum extraction](../cad/evidence/r07-connector-datum.json) identifies exactly 10/30 solder feet. The supplied manufacturer model has a 2.1 mm total envelope, compared with the catalog's nominal 2.0 mm; the source envelope is retained for clearance. [Hirose 30-way specification and CAD](https://www.hirose.com/en/product/p/CL0586-0525-1-55), [10-way](https://www.hirose.com/en/product/p/CL0586-0522-3-55).

定位依据为厂家焊脚基准面、0.5 mm 节距和插入口方向，仅刚体变换、不缩放。厂家模型完整高度为 2.1 mm，目录标称 2.0 mm；保留较大的实际 CAD 包络用于净空检查。

## AD-ICD-FFC-001 — open critical interface / 关键未决接口

Molex identifies [0150200323](https://www.molex.com/en-us/products/part-detail/150200323) as 127 mm / 30 contacts and [0150200095](https://www.molex.com/en-us/products/part-detail/150200095) as 30 mm / 10 contacts; both are **Type A, same-side contacts**. Both end connectors use bottom contacts. With their current identical pad-number orientation, an uncrossed same-face cable is predicted to map **i → N+1−i**, not the required i → i. This is a geometric inference from the source definitions and PCB numbering, not a measured continuity result.

Molex 确认两条现选排线均为 Type A 同面触点，两端 FH12 均为底接触。依据当前相同的焊盘编号朝向，几何推导为 **i → N+1−i**，与所需逐针直连矛盾。这是厂家定义及 PCB 编号支持的推导，尚无实物导通测试。

A simple reference pose makes the issue visible: place two face-up identical connectors with their openings facing each other. Their numbered rows oppose; a flat same-face cable connects the first conductor to the opposite row end. Folding or rotating the boards preserves conductor identity and does not convert that permutation to 1:1.

将两个相同连接器正面向上、插口相对，编号行方向相反；同面平排线把一端首针连到另一端末针。折弯排线或旋转板卡不会改变导体对应关系。

| Link / 线束 | Predicted conflict / 推导冲突 |
|---|---|
| Main J13 → Voice A J1 | 1 GND → 30 5V_PROTECTED; 30 5V_PROTECTED → 1 GND |
| Voice A J9 → MIC-A J1 | 2 3V3_VOICE → 9 GND; 9 GND → 2 3V3_VOICE |

[All-pin audit with current PCB hashes](../cad/evidence/r07-ffc-pin-audit.json). The earlier engineering statement that folding Type A establishes the required connection is withdrawn in both languages. The BOM and electrical CAD are unchanged. The candidate resolution is an opposite-face cable with qualified pitch, length and reinforced-end thickness, or an explicit electrical endpoint remap. No replacement MPN has been selected or ordered. Closure requires independent contact/pin review, all-pin unpowered continuity and power-to-ground isolation. Cable route, bend radius, insertions and maintenance slack remain open until that choice is resolved.

完整引脚表及当前 PCB 哈希见上述核查记录。中英文工程说明已撤回“折弯 Type A 即可直连”的说法，BOM 和电路保持不变。候选解决方向为确认尺寸与端部厚度的异面排线，或正式修改一端电气引脚映射；尚未替换或采购。关闭条件为独立复核接触面/引脚、断电逐针导通及电源对地隔离检查。之后才能冻结完整走线、弯曲、插入与维修余量。

## Saved model and verification / 保存与核验

- [Fusion archive](../cad/fusion/AgentDock_R07_Compact_ExactFFCConnectors.f3d), [STEP](../cad/fusion/AgentDock_R07_Compact_ExactFFCConnectors.step.gz).
- [Front / 正视](../cad/fusion/R07_front.png), [top / 顶视](../cad/fusion/R07_top.png), [right / 右视](../cad/fusion/R07_right.png), [internal / 内部](../cad/fusion/R07_internal.png), [connector detail / 连接器局部](../cad/fusion/R07_interconnect_detail.png).
- [Reopen check / 重开核验](../cad/fusion/r07-reopen-qa.json): four exact connector bodies against 1,416 other visible bodies; no intersection above 0.005 mm³ reported, no boolean errors. Three 4 mm front reading gaps and 72 leaves retained.

The check covers connector replacement and the stated compact invariants. It does not establish complete assembly, dynamic leaf release, cable continuity or physical acceptance. R06 control qualifications and all unresolved mechanism, optics, acoustic, harness and exact-part coverage items remain active.

本次检查仅覆盖连接器替换与所列紧凑尺寸，不代表完整总装、动态翻页、线束导通或实物验收。R06 控件的限定及未完成的机构、导光、声学、线束、准确型号覆盖继续保留。
