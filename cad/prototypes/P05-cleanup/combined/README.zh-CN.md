# P05 NFC＋按钮合并单盘

[English](README.md) · [装配说明](ASSEMBLY.zh-CN.md) · [测试表](TEST_RECORD.zh-CN.md)

本版按用户要求，把原NFC盘和按钮B4_X盘合并为**一盘25件**。没有修改零件几何、数量、朝向或工艺参数，只移动了XY位置。旧两盘文件保留；本次打印使用本目录单盘文件。

- 可编辑工程：[projects/P05_NFC_BUTTON_X1C_PLA_04.3mf](projects/P05_NFC_BUTTON_X1C_PLA_04.3mf)
- 已切片文件：[print/P05_NFC_BUTTON_X1C_PLA_04.gcode.3mf](print/P05_NFC_BUTTON_X1C_PLA_04.gcode.3mf)
- 普通G-code备用：[print/P05_NFC_BUTTON_X1C_PLA_04.gcode](print/P05_NFC_BUTTON_X1C_PLA_04.gcode)

**只打印一次，三种文件格式不要各打一遍。**建议在Bambu Studio通过“文件→打开”加载可编辑工程，保留项目参数。核对X1 Carbon／0.4 mm喷嘴／PLA／纹理PEI板；若材料或板材不同，改为实际配置后重新切片。保持100%比例、现有方向、自动支撑及按层打印，不改成逐件打印。适用条件一致时，已切片的`.gcode.3mf`可复制到microSD卡，由打印机文件菜单选中。不要解压这个`.gcode.3mf`文件。

预计**6小时54分43秒，74.50克**；原两盘为7小时03分54秒／74.82克，本版少9分11秒、0.32克。合并主要减少换盘和第二次启动。时间不含支撑清理与装配。单盘可选现有一种颜色，不需换色。

![单盘摆放](images/COMBINED-plate_1.png)

包含NFC开放卡槽、卡片、顶部释放弹臂、根部销4件；完整按钮及整体支承19件；备用1.0／1.4 mm弹簧2件。1.2 mm弹簧在按钮零件内；三种弹簧每次只装一种。开关联动仍需要实际NKK FB15ANEP4及M5螺母、4颗M2.5×20螺钉、两根绝缘线和万用表，这些不能打印。不需要额外金属回位弹簧。

零件矩形包络间保留8 mm，原3 mm裙边设置不变。实际挤出连同支撑／裙边占用X20.722–228.878、Y28.794–215.108 mm，最高53 mm，位于打印范围内并避开禁区；25件、校验和、配置、无警告和摆盘检查通过。实物配合、自动选路、清支撑便利性仍待测试。

当前仅新增合并切片文件；原Fusion模型、旧切片和主线程登记文件均未改动。见[evidence/toolpath-qa.json](evidence/toolpath-qa.json)及[evidence/layout.json](evidence/layout.json)。
