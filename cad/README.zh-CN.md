# AgentDock CAD

[English](README.md)

**当前：R31 A11，装配凹字编号与整机打印套件。** 先在 KiCad 完成 LED／现成自锁按钮 PCB 升级和视觉检查，再接入整机 Fusion 装配。四块控制 PCB 现已处于相同下沉高度，键帽留待后续设计。当前选择 133 件、9 盘 X1 Carbon 整机打印，用于不装电子器件的模拟装配；P07 小样已按用户要求撤回。

| 用途 | 当前记录 |
|---|---|
| 整机、尺寸及检查 | [R31 A11](assemblies/R31-simple/README.zh-CN.md) |
| Fusion 原生文件 | [A11 F3D](assemblies/R31-simple/native/AgentDock_R31_A11_AssemblyLabels.f3d) |
| 整机打印包 | [A11：9盘](assemblies/R31-simple/manufacturing/A11-labeled/README.zh-CN.md) |
| 给用户转发 TA 的 PCB 包 | [R31 交付](../releases/r31-controls-2026-10-29/README.zh-CN.md) |
| 当前接口与待办 | [设计地图](DESIGN_MAP.zh-CN.md) |
| 修订原因与旧方向 | [设计历史](DESIGN_HISTORY.zh-CN.md) |
| 私有 Fusion 模型链接 | [云端索引](CLOUD_INDEX.zh-CN.md) |
| 机器可读当前选择 | [当前设计](registry/current-design.json) |
| 原生脚本入口 | [AgentDockCAD](tools/AgentDockCAD/AgentDockCAD.py) |

继续使用长期分支 `cad/mechanical-design`。R31 电路变更位于 `pcb/r31/`，没有合入或替代已发布主板基线。主板、MIC-A 和所有 FFC 的位置、方向及引脚含义保留。当前 CAD 使用已检查的 R31 Voice A／按钮面板 STEP 接口。

A06 去掉自制选择器凸轮、NFC 卡扣、燕尾和叠层夹具，改直柱、横梁、平板，以简单定位凸点和胶固定。保留翻页功能所需几何。原生静态干涉、运动预留、卡片／盖板退出、连接器操作及 MIC 路径检查在记录范围内通过。Fusion 剖面确认三槽按钮下沉。标称数字净空不代表实物、胶粘强度或整机功率验收。

P05 因实物反馈不佳撤回；P06 仅保留为初步研究，不是当前 prototype 指令。R30 A43 及更早原生模型作为历史保存。旧文件里的打印选择或“等待 P05 后再设计”不再是当前计划。后续另做键帽和实物验证；本轮已完成本地打印方向研究，未发布打印任务。

## 原生文件与同步

每个维护版本单独保存到本地和现有私有 **AgentDock → CAD Review** Fusion 项目。遵守[同步规则](SYNC_POLICY.zh-CN.md)，确认云端处理完成并重开当前版本。A11 云端 v1 已重开，可见实体摘要及继承网格与本地一致，无隐藏旧装配。[云端检查](registry/cloud-reopen-qa.json)明确摘要一致不等于精确拓扑等价证明。

下一轮用 `revision_copy.py` 新建命名副本，不得追加旧装配再隐藏。只开当前所需文件，保留用户编辑，导出／核验后关闭。A06 及更早构建快照是执行历史，不是覆盖当前文件的命令。模型是可编辑直接 B-Rep，不是完全参数约束的时间线。

原生／STEP／网格采用 Git LFS。克隆后安装 Git LFS 并运行 `git lfs pull`，指针文本不是 CAD 文件。保留厂商模型来源；`archive/` 会话／恢复存档不是制造认可版本。

主动修改后运行 `python3 cad/tools/catalog.py --write` 再 `--check`。只暂存本轮工作及中英配对说明；常规授权推送前核对 SSH 远端，不用文本合并原生模型。实物配合、FFC／线束、键帽、强度、翻页、RF／音频、LED 亮度和实测功耗仍待验证。

A08 底座恢复为左右两个一体半壳，底板、侧壁及按钮直柱一起打印，两个短凸点定位后粘接中缝；133 个当前打印件的本地切片均未生成支撑，实测尚未完成。

A09 将录音／总控面板整体下移 6 mm，并删除右横梁垫高台。四块 PCB 底面均 Z61.4，释放按钮顶部均 Z77.195，顶盖上露出 5.195 mm。现有 PCB、FFC 连接器及左右一体底座保持。

A11 在 46 个大件上增加 0.4 mm 深的字母－数字凹字；同类槽位件数字 1／2／3 对应从正面看左／中／右。外廓、定位结构、四键齐平高度、PCB／FFC 和 NFC 2 mm 深坑保持。87 件保持原网格（72 片薄翻片及 15 个较小传动件）。整套仍为 133 件／9 盘，预计62小时39分50秒／1021.76 g；相对 A10 仅增加19分02秒。所有切片支撑路径和警告为零；本地及私有 Fusion v1 已重开，未进行实物验收或发送打印任务。

[装配编号与盘号对照](assemblies/R31-simple/manufacturing/A11-labeled/ASSEMBLY_IDS.zh-CN.md)。
