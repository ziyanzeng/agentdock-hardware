# R13 Hall retention and service — design addendum

Revision R13 · 2026-10-25 · Review geometry, not manufacturing release. Applies to AD-MR-HALL-01/02/03/04/05 and AD-MR-JNT-04. R12 electronic configuration is preserved.

## English canonical

Each slot now uses three revised printed parts: a recessed Hall carriage, a removable rear cover and a right support with an integral shelf. The shelf reaches the source frame's actual front upright; its rear bounding box alone did not provide a solid attachment. Nine final printed bodies each have one connected lump. The head bezel captures the actual TI package shoulders; only its sensing face is exposed. PCB edge seats and cover stops avoid the solder-pad region. The nominal rear head stop gap is 0.2 mm. A dedicated channel allows the formed leads to pass when the soldered probe is extracted.

Two M2×6 screws secure each cover, and two clamp its adjustment tab at 5 mm pitch. There are twelve screws and twelve M2 nuts in total. The screw model is the unmodified Wurth 00972 6 STEP; head Ø3.8 × 2 mm, nominal length 6 mm, 1.5 mm socket. The 030092 brass nut is a dimensional derivative: AF4 × 1.6 mm, simplified thread envelope. It is not a downloaded nut model. Both are proposed mechanical hardware, not purchased parts and not changes to the electrical BOM. Supplier CAD depicts separate shank/thread/head solids; its internal overlap is retained. These solids do not establish physical thread engagement.

The shelf thickness is 2.25 mm; the clamp tab has 1.75 mm material below its recessed head seat. The nominal bearing stack is therefore 4.0 mm before the 1.6 mm nut, leaving 0.4 mm screw projection. Cover screws project 0.6 mm beyond their nuts. Nominal clearance bores are Ø2.3, nut pockets AF4.3 and head recess width 4.1 mm. These are design targets pending the actual P1S material, nozzle and fit coupon. The 7 mm adjustment slots are not a released 7 mm motion range: package, magnet, shelf, neighboring parts and tolerance limits must bound usable travel before release.

Assembly intent: preload side-access cover nuts, place the soldered Hall/PCB subassembly into the carriage, fit the rear cover and its screws, load the clamp nuts from below, then locate and clamp the carriage on the shelf. Maintain the R12 head pose and nominal 1.7 mm magnet gap. Torque, friction, plastic creep and lead-forming process remain open. Validate Hall switching with the selected fasteners and magnet; nominal CAD clearance is not magnetic qualification.

The reopened archive checks 57 new bodies against 2226 others and all new cross-component pairs at a 0.005 mm³ overlap threshold, with no reported interference or calculation error. The twelve supplier screw internal overlaps match source geometry within a 0.001 mm³ numerical comparison tolerance. Six head-only displacement probes per slot show closed-cover capture within 0.5 mm in each axis direction; this is a geometric bound, not a retention-force test. Cover and populated probe extraction are sampled from 0 to 8 mm along +X in 0.5 mm increments, with the cover removed before probe extraction. All samples are clear. Twelve Ø4 × 20 mm external tool envelopes pass for removed single-slot modules. Side tools for slots 1 and 2 hit adjacent slots in the complete assembly, so in-place cover service is not claimed. The whole-module removal sequence and its cables remain unfinished.

All 72 leaves, three 4 mm lid gaps and three 12 mm NFC exposures remain. Native archive, STEP and views are in [the CAD index](../cad/README.md); detailed checks are in [R13 QA](../cad/fusion/r13-reopen-qa.json). The whole initial assembly goal remains open, including exact CAD coverage, other mechanism fasteners, push-push latches, optics, acoustics, cable routes and AD-ICD-FFC-001.

## 完整中文对应

每槽修订三个打印件：内埋 Hall 滑座、可拆后盖和带一体支撑板的右侧架。支撑板连接原模型实际存在的前立柱；仅依据后侧包围盒无法建立实体连接。最终九个打印件各有一个连续实体。头部限位包住准确 TI 塑封体的肩部，只露出感应面。PCB 边缘座与后盖限位避开焊盘，头部后限位标称间隙为 0.2 mm。独立通道让已焊接探头抽出时的折弯引脚可以通过。

每槽后盖用两颗 M2×6 螺钉，调整耳板另用两颗，夹紧螺钉间距 5 mm；三槽共十二颗螺钉与十二颗 M2 螺母。螺钉采用未修改的 Wurth 00972 6 STEP：头部 Ø3.8×2 mm、标称长度 6 mm、内六角 1.5 mm。030092 黄铜螺母采用供应商尺寸派生：对边 4 mm、高 1.6 mm，螺纹简化为包络，尚未下载其供应商 CAD。两者均为未购买的机械候选件，不修改电气 BOM。螺钉原 CAD 包含独立杆部、螺纹与头部，保留其内部交叠；这些实体不代表真实螺纹啮合已验收。

支撑板厚 2.25 mm，夹紧耳板沉头座下厚 1.75 mm，标称夹紧叠层共 4.0 mm，加 1.6 mm 螺母后留 0.4 mm 螺钉伸出。后盖螺钉超出螺母 0.6 mm。通孔目标 Ø2.3、螺母袋对边 4.3、头部槽宽 4.1 mm；待实际 P1S 材料、喷嘴与配合试片核实。7 mm 长调整槽不代表已批准 7 mm 调整行程：有效行程还须由封装、磁铁、支撑板、邻件及公差共同限定。

装配方向：先侧向装入后盖螺母，将已焊接的 Hall/PCB 子组件装入滑座，装后盖与螺钉，从下方放入夹紧螺母，再将滑座定位夹紧于支撑板。保留 R12 头部位置与标称 1.7 mm 磁铁间距。扭矩、摩擦、塑料蠕变及引脚成形工艺仍待确定；须带实际紧固件与磁铁测试 Hall 开关，几何净空不能代替磁性能验证。

重开归档后检查 57 个新增实体对其余 2226 个实体，以及所有新增组件间组合；以 0.005 mm³ 为交叠阈值，未报告干涉或计算错误。十二处供应商螺钉内部交叠与源模型的数值比较容差为 0.001 mm³。每槽对单独头部沿六方向移动 0.5 mm，均被合盖结构阻挡；这是几何限位检查，不是保持力测试。后盖、应装探头分别沿 +X 从 0 到 8 mm、步长 0.5 mm 进行抽出采样，探头检查前先移除后盖；全部采样无干涉。取出单槽后，十二个 Ø4×20 mm 外部工具包络均通过。整机中第一、二槽侧向工具会碰邻槽，因此不宣称可原位拆后盖；完整单槽拆出顺序和线束仍未完成。

保持 72 片翻牌、三处 4 mm 盖板间隙、三处 12 mm NFC 外露。原生归档、STEP 与视图见 [CAD 目录](../cad/README.zh-CN.md)，详细检查见 [R13 QA](../cad/fusion/r13-reopen-qa.json)。完整首轮总成目标仍未完成，包括准确 CAD 覆盖、其他机构紧固件、push-push 锁止、光学、声学、线束以及 AD-ICD-FFC-001。
