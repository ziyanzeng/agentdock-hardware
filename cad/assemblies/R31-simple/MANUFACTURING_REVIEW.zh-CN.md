# A12 当前制造与排版检查

[English](MANUFACTURING_REVIEW.md) · [五盘打印说明](manufacturing/A12-compact/README.zh-CN.md) · [编号表](manufacturing/A12-compact/ASSEMBLY_IDS.zh-CN.md)

当前为 128 个单连通、闭合的打印网格，41 个大件带刻字；72 片叶片和 15 个小传动件以文件 ID 对照。全部来源、变换、尺寸、盘号和哈希见 [packing.json](manufacturing/A12-compact/evidence/packing.json) 及 [PARTS.csv](manufacturing/A12-compact/PARTS.csv)。

五盘最终切片共 117368 秒（32 小时 36 分 08 秒）、480.07 g，均无生成支撑、无警告，brim 与实际挤出边界在打印区内。层高、速度、材料条件见打印说明；没有实测成形或发送打印任务。原生装配及私有 Fusion v1 重开一致，静态与运动预留、卡片拔出和 FFC 数字检查在 [A12 evidence](evidence/A12/) 中。

A11 及更早制造检查是历史，不可把旧零件数、尺寸、盘号或通过记录直接套到 A12。实物配合、胶粘强度、齿啮合、读卡、走线和电气测试仍待进行。
