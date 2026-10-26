# R23 — ST-linked MCU package reference / ST 入口 MCU 封装参考

Status: scoped placement review, source dimensional qualification OPEN. Parent: R22. Requirements: AD-MR-CFG-03, AD-MR-PCB-03. No electrical CAD, BOM, procurement or mechanism changes.

## English canonical record

ST's official STM32G431RB CAD Resources page links Ultra Librarian. Exact STM32G431RBT6 was selected and its original ZIP/STEP preserved. This is a manufacturer-linked Ultra Librarian package model, not authenticated factory-authored geometry. It contains66 solids:64 leads, the package body and a pin-one mark.

The source replaces only the native mainboard:U1 package reference in a new assembly; the old package remains hidden. Placement uses the native KiCad audit at UV(30,30),90°: world(38,40,11.6) mm,180°. Source pin1 is at local−X,+Y; numbering follows ST's outline counterclockwise around the body. All source solids receive the same rigid transform, including a+0.00025 mm seating correction for the source's negative lead-floor coordinate. No source body is scaled or trimmed.

| Check against ST DS12589 Rev6 pp178–179 | Source measurement | Finding |
|---|---:|---|
| A≤1.600 mm | 1.600250 excluding mark;1.603250 including mark | source exceeds limit |
| A2=1.350..1.450 mm | body thickness1.549000 mm | source exceeds limit |
| b=0.170..0.270 mm | lead width0.304000 mm, including bottom section | source exceeds limit |
| D/E nominal12 mm | 11.994 mm span | nominal difference recorded |
| D1/E1 nominal10 mm | 10.008 mm | nominal difference recorded |
| lead pitch0.5 mm | 0.5 mm | matches nominal |

The model therefore remains explicitly unqualified to the manufacturer's dimensions. It may be used as a tagged spatial reference in this review, but it does not close exact CAD/maximum-envelope or solder-joint acceptance. The native footprint, pad dimensions and part choice are unchanged.

The reopened local F3D has66 new bodies against2659 other visible bodies; no new-to-rest or internal pair intersects above0.005 mm³, with no Boolean errors. All66 transformed originals have zero bidirectional Boolean difference. All64 lead-bottom projections overlap the corresponding native pad and seat at PCB top to numerical tolerance. The source lead is0.004 mm wider than a0.300 mm pad, resulting in0.002 mm lateral overhang on each side; overlap is not full pad containment or solder acceptance. There remain72 leaves, three4 mm front gaps and three12 mm NFC exposures.

LDL1117S33R was selected/submitted through the official ST embedded UL form, but no file was observed in Downloads. The direct UL page requires an account. It remains unresolved and its existing generic package stays active. Do not count form submission as a retrieved source. Remaining Murata, LED/discrete and external-module source gaps remain explicit.

R23 is saved locally as F3D/STEP and in the AgentDock Fusion project. Original visualization and R22 archive remain unchanged. The complete-model objective remains incomplete; FFC pin mapping, switch insertion, full flip release, voice push-push, optical/acoustic routes and full harness/service checks remain open.

## 中文完整对应记录

ST 官方 STM32G431RB 的 CAD Resources 链接到 Ultra Librarian；已选择准确型号 STM32G431RBT6，保留原始 ZIP/STEP。这是厂家入口链接的 Ultra Librarian 封装参考，不是已认证的厂家自制几何。源文件含66个实体：64个引脚、封装本体及1脚标记。

新总装只替换原主板 mainboard:U1 的通用封装参考，旧件保留为隐藏状态。按原生 KiCad 台账 UV(30,30)、90°放置，世界坐标为(38,40,11.6) mm、180°。来源1脚位于局部−X,+Y，依 ST 顶视图沿本体逆时针编号。全部源实体采用同一刚性变换；因源引脚底面为负值，整体增加0.00025 mm落板修正。没有缩放或修剪源模型。

上表与 ST DS12589 Rev6 第178–179页比较：来源总高不含标记1.600250、含标记1.603250 mm，超过A最大1.600；本体厚1.549000超过A2最大1.450；引脚包括底部截面宽0.304000超过b最大0.270。引脚跨度11.994相对标称12、本体10.008相对标称10的差异也保留；0.5 mm脚距一致。

因此模型明确保持“厂家尺寸尚未合格”的状态，可作本次带标识的空间参考，不能关闭精确 CAD、最大包络或焊接验收。原生封装、焊盘及选型均未修改。

重新打开本地 F3D 后，66个新增实体对其余2659个可见实体及新增实体内部未发现超过0.005 mm³的交叠，无布尔错误。66个实体与刚性变换后源件双向差集均为零。64个引脚底部投影均与对应原生焊盘重叠，落板高度在数值精度内一致。来源引脚比0.300 mm焊盘宽0.004 mm，两侧各超出0.002 mm；投影相交不等于完全落在焊盘内，更不等于焊接验收。72片翻片、三处4 mm前缘间隙、三处12 mm卡片外露保持。

LDL1117S33R 已通过 ST 内嵌 UL 表单选定并提交，但尚未观察到下载文件；UL 直接页面要求账号。该模型仍未解决，现有通用封装继续保留。不能把提交表单算作取得模型。其余 Murata、LED/分立及外接模块来源缺口继续列明。

R23已保留本地 F3D/STEP并保存到 AgentDock Fusion 项目；原示意图与R22档案未变。完整模型目标仍未完成，FFC引脚对应、开关装入、完整翻页释放、语音push-push、导光/声道及全部线束/维护检查仍未闭合。

## Evidence / 证据

- [Native](../cad/fusion/AgentDock_R23_ST_Package_Review.f3d), [STEP](../cad/fusion/AgentDock_R23_ST_Package_Review.step.gz), [mainboard](../cad/fusion/R23_mainboard.png), [MCU](../cad/fusion/R23_MCU_iso.png)
- [Integration and dimensions](../cad/fusion/r23-integration.json), [reopened QA](../cad/fusion/r23-reopen-qa.json), [download hashes](../cad/evidence/r23-st-downloads.json), [native pads](../cad/evidence/r23-native-pads.json), [cloud identity](../cad/fusion/r23-active-document.json)
- [Official ST product](https://www.st.com/en/microcontrollers-microprocessors/stm32g431rb.html), [linked UL source](https://vendor.ultralibrarian.com/stmicro/embedded?rpn=STM32G431RB&language=en)
