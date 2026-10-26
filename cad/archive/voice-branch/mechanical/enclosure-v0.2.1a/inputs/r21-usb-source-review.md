# R21 — USB source and PCB fit review / USB 来源与穿板配合核验

Status: scoped nominal CAD review. Parent: R20. Requirements: AD-MR-CFG-03, AD-MR-PCB-03, AD-MR-CAB-04. Native PCB/BOM, shell design and all R20 mechanical geometry are unchanged.

## English canonical record

The USB4085-GF-A source downloaded from a public CADLAB repository is not authenticated as factory CAD. The original STEP contains16 solid pin tails and233 surface bodies. Native Fusion stitching at0.001 mm leaves the shell open; a separate0.01 mm trial closes the external shield into one379-face solid, but five internal surface bodies remain open. Both trials are retained, along with the original source and hashes.

GCT's current official USB4085 drawing, revisionB dated28/02/23, was downloaded and inspected. The stitched shield is8.94 mm wide,3.46 mm above its nominal PCB seating plane and9.145586 mm long; the drawing calls for8.94 mm,3.46 mm and9.17±0.30 mm respectively. Source shell stake tips extend2.10 mm below the seating plane. These checks establish selected nominal dimensions, not maximum tolerance coverage or complete source authenticity.

A first hybrid integration found0.142426 mm³ overlap between the stitched shield and retained KiCad internals. That version was rejected, not trimmed or waived. Its native/STEP/QA evidence remains under `cad/evidence/superseded-progress/r21-hybrid-first-pass-*`.

**Final assembly policy:** retain the original complete KiCad shield and internal reference; replace only the16 pin-tail solids with their unchanged public-source solids. Import the stitched shield as `AD-R21_USB_SHELL_REFERENCE`, explicitly hidden and not accepted for the active assembly. It is preserved in the native archive for dimensional comparison; the visible-geometry STEP retains the original active shell. The close-up source image intentionally shows the hidden reference for inspection and is not the active hybrid assembly.

The rigid source placement maps sourceX→−Y, sourceY→Z, sourceZ→−X, with translation(9.74,40,11.6) mm. Current native mainboard:J2 is at board UV(32.975,6.1),180°, on the1.6 mm PCB. All16 pin centers match their native target holes to numerical tolerance; every pin section within the complete PCB thickness lies inside itsØ0.40 mm drill. No PCB pad, hole, net or component choice was edited.

Reopening checks16 active source bodies against2620 other visible bodies with no intersections above0.005 mm³ and no Boolean errors. All16 original pin solids have zero bidirectional Boolean residual after rigid placement. All17 imported source/derived solids also match their selected STEP reference. The repaired shell is verified hidden.72 leaves and three4 mm lower reading gaps remain unchanged.

This does not complete the all-BOM factory-model goal, validate soldering, qualify USB plug overmolds/cable access or establish physical fabrication readiness. The complete USB factory source, internal surface repair and authenticated maximum envelope remain open. All R20 and R19 service/FFC/switch issues continue. No new account, terms acceptance, purchase or electrical edit occurred.

Evidence: [source record](../cad/evidence/r21-usb-sources.json), [reopen QA](../cad/fusion/r21-reopen-qa.json), [original pin fidelity](../cad/fusion/r21-original-pin-fidelity.json), [Fusion archive](../cad/fusion/AgentDock_R21_USB_Source_Review.f3d), [STEP](../cad/fusion/AgentDock_R21_USB_Source_Review.step.gz), [cloud identity](../cad/fusion/r21-active-document.json).

## 中文对应记录

本版为限定范围的名义CAD核验，继承R20；原生PCB/BOM、外壳设计及R20机构不变。

公开CADLAB仓库中的USB4085-GF-A模型没有被认证为厂家CAD。原STEP含16个实体焊脚及233个曲面。Fusion以0.001 mm缝合仍未闭合；另一次0.01 mm试验将外屏蔽壳闭合为379面单一实体，内部仍剩5个开放曲面。原始来源、两次试验及哈希均留档。

已下载并检查GCT官方USB4085尺寸图，B版日期28/02/23。修复壳体宽8.94 mm、板顶以上高3.46 mm、长9.145586 mm；图纸对应为8.94、3.46及9.17±0.30 mm。屏蔽壳脚伸至板顶以下2.10 mm。这只核对选定的名义尺寸，不代表最大公差包络或完整来源真实性验证。

首次混合整合中，修复壳体与KiCad内部参考重叠0.142426 mm³。该方案未被接受，没有削切来源或豁免干涉；失败版本原生档、STEP、QA保存在上述superseded-progress路径。

**最终总装保留完整原KiCad屏蔽壳与内部参考，只替换16个未修改的公开来源焊脚实体。** 修复壳体以`AD-R21_USB_SHELL_REFERENCE`导入并明确隐藏，未接受为当前装配壳体。原生归档保留它供尺寸比对；按可见几何导出的STEP保留原装配壳体。来源局部截图特意显示该隐藏对照，不能当作当前混合总装。

刚体变换为来源X→−Y、Y→Z、Z→−X，平移(9.74,40,11.6) mm。原生主板J2板内位置(32.975,6.1)、旋转180°、板厚1.6 mm。16个焊脚中心与原生孔位在数值误差内一致，完整板厚内的脚截面均位于Ø0.40 mm钻孔内；没有修改焊盘、孔位、网络或选型。

重新打开归档后，16个当前可见来源实体对2620个其余可见实体无超过0.005 mm³的干涉及布尔错误。16个原始焊脚刚体放置后双向布尔差均为零；17个导入的来源/衍生实体也与所选STEP参考一致。修复壳体确认隐藏，72片翻牌及三个4 mm下缘间隙不变。

完整BOM厂家模型目标仍未完成，不能据此宣称焊接、USB插头外模/线缆操作空间或打印制造已验收。完整USB厂家来源、内部曲面修复及最大包络资格仍未决；R20/R19的维护、FFC和按键问题继续保留。本轮未注册账号、接受新条款、采购或修改电路。
