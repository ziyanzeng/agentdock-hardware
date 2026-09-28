# 机械设计

[English](../../mechanical/README.md) · [R1 板级 STEP](../../mechanical/agentslot_g431_R1_placement.step)

STEP 表示暂定 PCB 与封装位置，不是完成的外壳或整机装配。基板 50 × 100 mm，USB 本体约外伸 2.51 mm。四个 M3/3.2 mm 非电镀孔的最终位置尚未机械验收。

装配 CAD 验收前需测量真实电机、读卡器、连接器与线缆空间，核对紧固件可达性、轴和显示机构间隙、Hall 磁极/气隙及读卡器间距。后续可编辑机械源文件保存在 mechanical/，STEP 用于跨工具审阅并标注源版本。区分实测与假定尺寸，在机械 Issue 关联证据。

2026-09-28 的 STEP 更新包含三组六针电机模块排针和六个测试点，已移除板载 ULN。USB4085-GF-A 已选定。外置驱动板及分接线束仍需实测装配空间。
