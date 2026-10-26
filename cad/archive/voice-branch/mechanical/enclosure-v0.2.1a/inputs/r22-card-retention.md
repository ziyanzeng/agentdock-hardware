# R22 — NFC card retention / NFC 卡片保持结构

Status: nominal CAD review, not physical acceptance. Parent: R21. Requirements: AD-MR-NFC-02, AD-MR-NFC-03, AD-MR-CFG-02. PCB, BOM selection, card/tag recesses and flip geometry remain unchanged.

## English canonical record

Three printed card guides now contain integral side cantilever detents, insertion/extraction ramps, outer travel guards, a positive card-bottom stop at Z38, and two bottom-access mounting feet each. They replace the previous unanchored concept flexures. Each guide is one connected solid. Six unchanged source Wurth 40243 10 M3×10 countersunk screws and six 032293 M3 nuts are proposed mounting hardware; no purchase or receipt is implied.

The arm section is 1.2×4.4 mm with 15.2 mm nominal root-to-load length. The nose has 0.75 mm nominal interference with the straight card edge, a 0.4 mm tip flat, and 2.3 mm ramp height in each direction. Arm-to-outer-guard clearance is 1.05 mm. Card bottoms seat at Z38; exposed card height remains 12 mm. Guide feet extend Z3..10; nut pockets have 5.8 mm across-flats clearance at Z6..8.65 and load from the front. Screw tails extend nominally 1.75 mm beyond the source nut. These are design dimensions, not print-qualified fits or final fastener torque limits.

The reopened archive contains five replacement printed parts (two base halves and three guides), each one body/one lump. 35 new bodies against 2625 other bodies have no intersections above 0.005 mm³ and no Boolean errors. Thirty source fastener bodies have zero bidirectional Boolean difference from their transformed originals. Of 36 new-pair overlaps, 30 are internal source screw overlaps and six are simplified screw/nut thread overlap; all match unchanged source pairs at the joint transform. This does not validate physical thread engagement.

The geometric motion check samples 273 card positions (three slots, 0..45 mm lift, 0.5 mm increments) with prescribed nose translations, requiring at most 0.75 mm deflection. It also samples 126 nut-loading positions and six Ø4.8 mm bottom tool-shank passages. All scoped checks pass. The flexing arm region is removed from the static obstruction test; actual bent-beam geometry, changing nose angle, friction, insertion/retention force, fatigue and guard contact are not simulated. Polymer, print orientation and physical coupons are required before calling this a qualified latch. Complete guide extraction and whole-device service remain open.

A first build placed the ramps outside the card depth. Its zero required deflection revealed missing engagement despite passing static clearance. That rejected build is retained under `cad/evidence/superseded-progress/r22-outside-ramp-first-pass/`. The corrected model includes a positive-engagement check and has 0.75 mm required deflection.

Cloud save: AgentDock_R22_Card_Retention, version 1, processing complete. Local F3D/STEP and source/QA files remain the review record. The original visualization is unchanged. AD-ICD-FFC-001 and AD-ICD-SW-001 remain open; this revision does not clear electrical power-up or manufacturing.

## 中文完整对应记录

三个打印卡槽导向件现包含一体式侧悬臂卡扣、插入/拔出斜面、外侧行程护挡、Z38 卡底硬止挡及各两个底部装配脚，替换旧的未锚固概念弹片。每个导向件为一个连通实体。拟用六套未经修改的来源 Wurth 40243 10 M3×10 沉头螺钉与 032293 M3 螺母固定；这不表示已采购或收到。

弹臂截面为 1.2×4.4 mm，根部至标称受力点长 15.2 mm。卡扣鼻对直卡边的标称干涉为 0.75 mm，尖端平段 0.4 mm，上下各有 2.3 mm 高斜面。弹臂至外侧护挡间隙为 1.05 mm。卡底在 Z38 落座，卡片外露仍为 12 mm。安装脚为 Z3..10；螺母腔对边 5.8 mm、高度 Z6..8.65，从前方装入。螺钉尾部标称伸出来源螺母 1.75 mm。这些属于设计尺寸，尚非打印配合或最终拧紧扭矩验收值。

重新打开原生档案后，五个替换打印件（底座左右件及三个导向件）均为单体、单连通块。35 个新增实体对其余 2625 个实体无超过 0.005 mm³ 的交叠，也无布尔运算错误。30 个来源紧固件实体与刚性变换后的原始实体双向差集为零。新增件内部共 36 对交叠：30 对属于来源螺钉自身，六对属于简化螺钉/螺母螺纹；均与同位置的未修改来源组合一致。这不构成实际螺纹啮合验证。

几何行程检查覆盖 273 个卡片姿态（三槽各上提 0..45 mm、步长 0.5 mm），给卡扣鼻指定横向位移，最大需要让位 0.75 mm；另检查 126 个螺母装入姿态及六条 Ø4.8 mm 底部工具杆通道，限定范围均通过。静态障碍检查移除了弹臂变形区域；没有模拟真实弯曲梁形状、鼻端角度变化、摩擦、插拔/保持力、疲劳和护挡接触。必须确定材料和打印方向并进行试样验证，才能称为可靠锁止机构。完整导向件拆出和整机维护仍未闭合。

首轮误把斜面放在卡片厚度范围之外，虽静态净空通过，所需让位为零揭示未啮合。该失败版本保存在 `cad/evidence/superseded-progress/r22-outside-ramp-first-pass/`。修正版新增正啮合判据，所需最大让位为 0.75 mm。

云端 AgentDock_R22_Card_Retention 已保存为版本 1，处理完成；本地 F3D/STEP、来源和 QA 构成审阅记录。原始 HTML 示意图未修改。AD-ICD-FFC-001 与 AD-ICD-SW-001 仍未闭合，本版不构成通电或制造放行。

## Evidence / 证据

- [Native archive](../cad/fusion/AgentDock_R22_Card_Retention.f3d), [STEP](../cad/fusion/AgentDock_R22_Card_Retention.step.gz)
- [Section](../cad/fusion/R22_card_section.png), [guide](../cad/fusion/R22_empty_guide.png), [assembly](../cad/fusion/R22_card_retention.png)
- [Reopened QA](../cad/fusion/r22-reopen-qa.json), [integration](../cad/fusion/r22-integration.json), [cloud identity](../cad/fusion/r22-active-document.json)
