# PCB 设计源文件

[English](../../pcb/README.md) · [主板工程](../../pcb/agentslot_g431.kicad_pro) · [Hall探头工程](../../pcb/hall_probe.kicad_pro) · [接口](interfaces.md)

用KiCad 10.0.6及其标准符号、封装、3D库打开。主原理图是一张A2、七个功能区；主板50×100mm、四层、78个封装（74个原理图封装和四个板上孔）。J3–J5连接外置电机驱动，J6–J8连接外置NFC，J9–J11连接远端Hall；没有逻辑接口被排除在PCB之外。

J2使用作业未修改的标准 `Connector_USB:USB_C_Receptacle_GCT_USB4085`；USB4085-GF-A已选定、取消DNP，本体约外伸2.51mm。不使用自制USB封装库。项目内 `AgentDock.kicad_sym` 和 `sym-lib-table` 仅提供准确Hall符号。

`hall_probe` 是单独12×18mm双层候选小板，整机装三块相同板；包含已购DRV5023AJELPGMQ1、100nF去耦及三针候选接口。上拉、串阻/滤波留在主板。线序、磁场方向及装配限制见[实施记录](sensor-implementation.md)。

需要紧凑短线分组和标准接地符号时，请打开独立的 [Hall 探头可读性副本](../../proposals/hall-probe-readability/review/README.zh-CN.md)。副本保留原有连接，不替代 PCB 的设计源原理图。

参阅[当前检查](validation.md)、[设计进度](design-review.md)和[线宽规则](routing-widths.md)。铜层修改后填铜、保存并运行 `python3 tools/hw.py verify --record`；外部编辑前后关闭/重新载入GUI缓冲。两条用户批准的标准USB板边丝印忽略保留，其他问题不能隐藏。电源选型和实物验证尚未完成，本目录不含制造发布包。
