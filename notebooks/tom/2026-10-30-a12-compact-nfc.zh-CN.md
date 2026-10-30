# 2026-10-30 — A12 紧凑整机与居中 NFC 卡片

[English](2026-10-30-a12-compact-nfc.md) · [Notebook 索引](README.zh-CN.md) · [当前 CAD](../../cad/assemblies/R31-simple/README.zh-CN.md)

事件及记录日期：2026-10-30，America/Chicago，依据本次持续设计会话。Tom 指定最大长度 246 mm、横放且焊有弯脚排针的 RC522、充足走线空间、抬高读卡区域、交错读取方向、朝天线开放的卡槽以及对称夹合卡壳。Codex 完成 CAD 实现、数字检查、打印文件和记录维护。不补造实物工作、出席或工时。证据仅属于决定、实现、计算和软件检查。

起点是提交 `3f34f60ac3f5ade7dabefe972532be2032bbdc97` 的 R31 A11：长 361.6 mm、左右两半底座、九盘打印。X1 Carbon [官方规格](https://public-cdn.bambulab.com/store/bambulab-X1-carbon-tech-specs.pdf?v=20250715085516)列出打印宽度 256 mm。式（1）：L = 256 − 10 = 246 mm，按 Tom 要求留量。真实电子元件及板上连接器接口保留原尺寸，通过调整打印结构和器件位置实现缩小。

A12 采用 246 × 124 × 57 mm 一体底座，两片盖板顶端 Z61，槽距 82 mm，叶片 52 × 20.4 × 0.5 mm，轴长 74 mm。四个按钮松开后仍等高露出盖面 5.195 mm。主板／Voice、MIC、驱动板按整组移动，没有修改 PCB。RC522 下缘 Z26；中间与两侧从卡片不同侧读取，中间一排前移 11 mm。模型明确显示名义弯脚排针、母头和 8 mm 线弯参考，实物尺寸尚未测量。

每张卡由两片平铺打印的薄壳组成，各有 0.64 mm 外壁和 1 mm 内槽，合起来腔深 2 mm、总厚 3.28 mm。四组对称边缘台阶在中面定位名义 Ø25.4 × ≤0.6 mm 贴片，一体凸点定位 A/B 两半，再沿周边粘合。贴片不粘在任何一侧外壁。三张完成的卡互换槽位，不增加活动铰链、螺丝或 prototype 小样。

原生检查发现并修正了读卡背板与支架重叠、卡槽边缘与 PCB 重叠、按钮柱挡住 FFC，以及顶横梁扫掠空间不足。立柱和横梁最终再抬高 2 mm，结构顶端 Z115。发生非相邻自交的 MIC 排线路径已排除。最终外露 FFC 路径为 147／119 mm，对应保留的 152／127 mm 选型长度；实际插入量、厂商弯曲半径与导通仍待验证。麦克风小孔改为 45° 菱形，惰轮在原外包络内补平一侧底面，避免生成支撑。

最终证据：[原生导出](../../cad/assemblies/R31-simple/evidence/A12/export.json)、[静态检查](../../cad/assemblies/R31-simple/evidence/A12/static-interference.json)、[21 项装配空间检查](../../cad/assemblies/R31-simple/evidence/A12/assembly-reserves.json)、[FFC 原生检查](../../cad/assemblies/R31-simple/evidence/A12/cable-native-clearance.json)、[FFC 自交及网格检查](../../cad/assemblies/R31-simple/evidence/A12/self-and-mesh-qa.json)、[排版](../../cad/assemblies/R31-simple/manufacturing/A12-compact/evidence/packing.json)及[刀路](../../cad/assemblies/R31-simple/manufacturing/A12-compact/evidence/toolpath-qa.json)。通过 computer use 操作 Fusion 和 Bambu Studio，目视检查了装配、走线、展开卡壳和实际打印排版。

最终 128 个打印件包含 72 片叶片、41 个带刻字编号的大件。600 次排版搜索得到五盘方案。X1C／Generic PLA／0.4 mm 最终切片预计 32 小时 36 分 08 秒、480.07 g，没有生成支撑或警告。这不代表已经证明全局最少盘数或实际打印质量；没有发送打印任务。

原生 SHA-256：`455bf3f73e0607852b2d5a93bbbdf35ad694c60534b0c35ad88e195ebfd8d5e1`。独立本地原生文件与私有 Fusion v1（`urn:adsk.wipprod:dm.lineage:KK-vFzqyRaGLgBhvsolh1g`）均重开核对，可见实体摘要和两条参考网格一致，没有隐藏旧几何。[云证据](../../cad/registry/cloud-reopen-qa.json)。

下一步由 Tom 在实验室打印五盘，用不带电路板和元件的整机模拟装配检查。空卡两半和维护连接面暂不永久粘合。贴片实物、读卡效果、插头配合、FFC 插入量、粘接、齿轮动态、音频和通电行为均未实测；键帽仍留待后续。已有 R31 增量 TA 制板包不变。

仓库全局 `tools/hw.py check` 仍报告已有 PCB 验证记录过期及四份生成文档漂移；本轮 PCB 和验证输入相对 HEAD 没有变更，未重跑或刷新电气验证。CAD 专项目录、网格、切片和重开检查单独记录。
