# 机械设计

[English](../../mechanical/README.md) · [R1 板级 STEP](../../mechanical/agentslot_g431_R1_placement.step)

STEP 表示暂定 PCB 与封装位置，不是完成的外壳或整机装配。基板 50 × 100 mm，USB 本体约外伸 2.51 mm。四个 M3/3.2 mm 非电镀孔的最终位置尚未机械验收。

装配 CAD 验收前需测量真实电机、读卡器、连接器与线缆空间，核对紧固件可达性、轴和显示机构间隙、Hall 磁极/气隙及读卡器间距。后续可编辑机械源文件保存在 mechanical/，STEP 用于跨工具审阅并标注源版本。区分实测与假定尺寸，在机械 Issue 关联证据。

2026-09-28 的 STEP 更新包含三组六针电机模块排针和六个测试点，已移除板载 ULN。USB4085-GF-A 已选定。外置驱动板及分接线束仍需实测装配空间。

[外置Hall与NFC安装方案](remote-sensors.md)：三块固定探头靠近最终驱动转鼓，三块独立读卡板靠近静止卡槽。拟定12×18mm Hall载板和卖家40×60mm读卡板尺寸均未完成实物几何验证。

本次传感器版本的主板STEP加入J6–J12、U4、复位与指示灯候选。[Hall探头STEP](../../mechanical/hall_probe_placement.step)为单独12×18mm双层摆件候选，整机复制三块。标准TO-92/LED/接口模型只作空间参考；实际标记面、引脚形状、LED颜色与线束余量仍需实测。
