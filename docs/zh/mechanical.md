# 机械设计

[English](../../mechanical/README.md) · [当前板源](../../pcb/agentslot_g431.kicad_pcb) · [版本](../../releases/v0.1.0/README.zh-CN.md)

已选 v0.1.0 基板为 **60×100 mm**、四层、四角定位孔，电机接口位于边缘便于接线。当前放置以原生板图/3D 查看器为准。旧 50×100 mm R1 STEP 已退出 main；尚未生成当前 LDO 主板 STEP，不可用旧模型确定外壳尺寸。

[Hall 探头 STEP](../../mechanical/hall_probe_placement.step) 对应未变更的独立 12×18 mm 探头，需三份。实际传感器引脚形状、标记面朝向及线束空间仍待核对。仓库还没有完整外壳或整机装配。

接受机械 CAD 前先测量电机、读卡器、连接器及线束包络。核对 USB 外伸、紧固件工具空间、转轴/翻片间隙、磁铁极性/气隙及读卡器间距。保留可编辑 CAD，区分实测与假设尺寸。见[远端传感器方案](remote-sensors.md)及[机械任务](https://github.com/ziyanzeng/agentdock-hardware/issues/7)。
