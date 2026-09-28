# PCB 设计源文件

[English](../../pcb/README.md) · [工程](../../pcb/agentslot_g431.kicad_pro) · [接口](interfaces.md)

用 KiCad 10.0.6 打开工程。原理图为单张 A2，六个功能区域；R1 是 50 × 100 mm 四层部分布局。需要 KiCad 标准符号、封装、模型库。J2 使用 CAD-assignment 同款标准 `Connector_USB:USB_C_Receptacle_GCT_USB4085`，无需定制 USB 库。

保留原文件 basename。R1 有 44 个封装（原理图 40 个，加四个板上孔），包括六个裸铜测试点。J3–J5 是外置电机模块六针排针；只有 J6–J8 仍因选型未定而不进板。J2 已选定 USB4085-GF-A，取消 DNP；标准封装不修改几何。USB 本体约外伸 2.51 mm。

参阅[当前证据](validation.md)、[设计约束](design-review.md)及[状态](STATUS.md)。真实铜层修改后，在 KiCad 填铜、保存、原生验证。同文件同时编辑需在 Issue 协调。本目录没有制造发布包。

[线宽与测试点](routing-widths.md)记录实际铜线及短引出例外。已删除旧 `AgentDock.pretty` 和 `fp-lib-table`。标准 USB 外形两段丝印跨板边，按用户要求逐项忽略并保存注释；铜层检查、未连接和原理图一致性通过。components 下原版库拷贝仅作资料。
