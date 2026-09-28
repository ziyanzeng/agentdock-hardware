# PCB 设计源文件

[English](../../pcb/README.md) · [工程](../../pcb/agentslot_g431.kicad_pro) · [接口](interfaces.md)

用 KiCad 10.0.6 打开工程。原理图为单张 A2，六个功能区域；R1 是 50 × 100 mm 四层部分布局。需要标准符号、封装、模型库，以及项目旁的 AgentDock.pretty。fp-lib-table 使用 `${KIPRJMOD}`，不依赖用户主目录路径。

保留原文件 basename。R1 有 37 个封装（导入 33，加四个板上孔）。J3–J8 为待定实物连接器的逻辑接口，暂不进板。J2 为 USB4085 候选/DNP，本地封装只去掉板外丝印，不改变焊盘。USB 本体约外伸 2.51 mm。

参阅[当前证据](validation.md)、[设计约束](design-review.md)及[状态](STATUS.md)。真实铜层修改后，在 KiCad 填铜、保存、原生验证。同文件同时编辑需在 Issue 协调。本目录没有制造发布包。
