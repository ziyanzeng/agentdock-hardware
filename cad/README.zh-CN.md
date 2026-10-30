# AgentDock CAD

[English](README.md)

当前：**R31 A12，246 mm 紧凑整机、NFC 贴片居中夹合卡片、五盘全套打印**。底座一体打印，四个按钮保持同一露出高度，支架使用直柱、直梁、平板。

| 用途 | 入口 |
|---|---|
| 装配与尺寸 | [A12 设计](assemblies/R31-simple/README.zh-CN.md) |
| 原生模型 | [A12 F3D](assemblies/R31-simple/native/AgentDock_R31_A12_Compact246.f3d) |
| 打印及装配编号 | [A12 五盘](assemblies/R31-simple/manufacturing/A12-compact/README.zh-CN.md) |
| 现有制板交付 | [R31 增量 TA 包](../releases/r31-controls-2026-10-29/README.zh-CN.md) |
| 接口／历史 | [设计地图](DESIGN_MAP.zh-CN.md) · [历史](DESIGN_HISTORY.zh-CN.md) |
| 私有云／当前选择 | [云索引](CLOUD_INDEX.zh-CN.md) · [登记表](registry/current-design.json) |

A12 没有修改 PCB、电路板上的 FFC 连接器位置、方向或针序，器件按整组重新摆放。P05/P06/P07 和 A11 打印选择均为历史。键帽和实体验证仍待后续；本包用于你在实验室进行不带电路板和元件的模拟装配，没有发送打印任务。

每次迭代保存为独立原生文件，同时维护 `cad/mechanical-design` 与私有 **AgentDock → CAD Review**。按[同步规则](SYNC_POLICY.zh-CN.md)使用 `revision_copy.py`，等待云处理完成并重新打开核对，随后关闭文档。不在模型里隐藏旧版本。原生文件为可编辑直接 B-Rep，并非完整约束的参数化特征时间线。原生／STEP／网格文件使用 Git LFS，克隆后运行 `git lfs pull`。

变更后运行 `python3 cad/tools/catalog.py --write` 及 `--check`，只提交本轮文件和对应中英文说明。已授权的正常推送使用核对后的 SSH 地址，不强推、不合并 main。数字检查和双端保存不等于实体验收。
