# 机械设计

[English](../../mechanical/README.md) · [当前板源](../../pcb/agentslot_g431.kicad_pcb) · [版本](../../releases/v0.1.0/README.zh-CN.md)

已选 v0.1.0 基板为 **60×100 mm**、四层、四角定位孔，电机接口位于边缘便于接线。当前放置以原生板图/3D 查看器为准。[R1 STEP](../../mechanical/agentslot_g431_R1_placement.step.gz) 明确属于历史 **50×100 mm** 模型，未重新导出为 LDO 装配，不能用它确定新版外壳宽度。

[Hall 探头 STEP](../../mechanical/hall_probe_placement.step.gz) 对应未变更的独立 12×18 mm 探头，需三份。实际传感器引脚形状、标记面朝向及线束空间仍待核对。仓库还没有完整外壳或整机装配。

接受机械 CAD 前先测量电机、读卡器、连接器及线束包络。核对 USB 外伸、紧固件工具空间、转轴/翻片间隙、磁铁极性/气隙及读卡器间距。保留可编辑 CAD，区分实测与假设尺寸。见[远端传感器方案](remote-sensors.md)及[机械任务](https://github.com/ziyanzeng/agentdock-hardware/issues/7)。

## 数字语音外壳需求

[v0.2.1a 外壳需求包](../../mechanical/enclosure-v0.2.1a/README.zh-CN.md) 覆盖 v0.2.0 主板、Voice A 与 MIC-A。AD-MRS-001 Rev 0.1 提交用户需求评审；MDD 与 Fusion 二维按独立评审节点继续。包含双语 Word/PDF 和可编辑工程台账，尚未发布完整外壳几何。
