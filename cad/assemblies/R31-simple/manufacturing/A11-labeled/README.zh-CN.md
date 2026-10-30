# Team 17 · R31 A11 整机打印与模拟装配

[English](README.md)

[装配编号对照表](ASSEMBLY_IDS.zh-CN.md)：按字母找零件类别，三组槽位按 1／2／3 对齐。

整套共 **9 盘、133 件，每盘打印一次**，其中 **46 个大件带 0.4 mm 深的字母－数字凹字**。预计合计 **62 h 39 min 50 s、1021.76 g**；准备至少 1.1 kg Generic PLA。编号版取代 A10 打印包；不要重复打印旧包。

在 Bambu Studio 打开 `projects/` 中的逐盘 `.3mf`，已带打印方向、排版及提速设置。`print/` 是对应的已切片 `.gcode.3mf`，供实验室确认机器配置后使用；`stl/` 为逐件模型，`parts.csv` 对应 Bambu 对象编号和 Fusion 组件。不要把 projects 和 print 当成两套重复打印。全部保持 100% 比例、原位置及“逐层”；不要自动重排或切换逐对象打印。

配置：**X1 Carbon、0.4 mm 喷嘴、Generic PLA、纹理 PEI 板**；喷嘴 220°C、热床 55°C，层高 0.16 mm／首层 0.20 mm，4 道墙、25% 填充、上下各 5 层。打印机用 Normal 100% 速度。长条薄翻片平放、无 brim；其余件外 brim 3 mm。自动支撑开启用于检查，最终 9 盘实际支撑路径均为零。待板冷却后取件，薄翻片沿板面轻取，避免扭折铰链。实验室若用不同热床板／喷嘴，应从项目文件选择实际配置后重新切片。

空走 300→400 mm/s，内壁／内部实心填充 60→100，稀疏填充 80→120；一般加速度 2000→4000、内壁 3000、空走 5000→7000 mm/s²。保留外壁 40、顶面 35、首层 20／填充30、桥接25 mm/s，外壁加速度1000；保留冷却和悬垂减速，耗材流量上限仍为 **8 mm³/s**。实际挤出速度受流量和冷却约束，不用 Sport／Ludicrous 倍速。该配置以保护外观和配合为目的；成形效果仍以实验室实物为准。

排版保留前沿校准区、切刀禁区及 brim／零件间距。400 组确定性排版尝试得到 9 盘；按本次方向与矩形留边策略，所需面积 472,531 mm²，而 8 盘可用面积只有 468,288 mm²，因此本策略下 9 盘已达下限；不声称任意形状嵌套的全局最优。

| 盘号（各1次） | 用途 | 件数 | 预计用时 | PLA | 项目 |
|---|---|---:|---:|---:|---|
| 01 | 右一体底座、控制／顶梁及导轨1 | 9 | 16 h 13 min 47 s | 290.07 g | [Team17_R31-A11_Plate01_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate01_QTY1_X1C_PLA_04.3mf) |
| 02 | 左一体底座、导轨3及4片翻片 | 7 | 13 h 51 min 06 s | 250.90 g | [Team17_R31-A11_Plate02_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate02_QTY1_X1C_PLA_04.3mf) |
| 03 | 支架直板、大／电机齿轮及控制梁 | 16 | 7 h 45 min 18 s | 121.39 g | [Team17_R31-A11_Plate03_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate03_QTY1_X1C_PLA_04.3mf) |
| 04 | 3张NFC卡、导轨2、15片翻片及小件 | 22 | 3 h 48 min 36 s | 49.95 g | [Team17_R31-A11_Plate04_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate04_QTY1_X1C_PLA_04.3mf) |
| 05 | 底梁、NFC前挡、鼓盘、惰轮及13片翻片 | 25 | 4 h 13 min 04 s | 56.92 g | [Team17_R31-A11_Plate05_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate05_QTY1_X1C_PLA_04.3mf) |
| 06 | 底梁、鼓盘、驱动垫及16片翻片 | 21 | 3 h 17 min 54 s | 41.72 g | [Team17_R31-A11_Plate06_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate06_QTY1_X1C_PLA_04.3mf) |
| 07 | 底梁、NFC前挡及18片翻片 | 20 | 3 h 04 min 07 s | 38.18 g | [Team17_R31-A11_Plate07_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate07_QTY1_X1C_PLA_04.3mf) |
| 08 | 右前／左后盖、读卡背板及2片翻片 | 6 | 5 h 07 min 53 s | 84.45 g | [Team17_R31-A11_Plate08_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate08_QTY1_X1C_PLA_04.3mf) |
| 09 | 左前／右后盖、读卡背板及3片翻片 | 7 | 5 h 18 min 05 s | 88.18 g | [Team17_R31-A11_Plate09_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate09_QTY1_X1C_PLA_04.3mf) |

建议先打 01、02 得到底座，随后 03 的支架与齿轮、04 的 NFC 卡／导轨；其余盘可按实验室时间安排。单台 X1C 需要 9 次打印；多台相同配置机器可并行。

模拟装配顺序：

1. 两个一体底座放在平面上，短凸点对合；先干装检查中缝和翘曲，确认后再粘。
2. 按组件编号安装控制横梁、翻页竖板／直柱和底梁。暂不安装 PCB、电子元件、线束，顶盖最后放上。
3. 先装 NFC 导轨并试插三张卡，再粘前挡板；圆坑朝读卡器一侧。本轮不需要贴 NFC。
4. 有实物轴和轴承时，再装鼓盘、齿轮、72片翻片及顶梁，并手动检查转动；没有轴／轴承时只能静态摆位，打印件本身不能代替这些五金。胶不要进入轴承转动圈、翻片铰链和活动间隙。
5. 最后放四块平盖，检查盖板落座、抽卡和整体结构。先保持可拆，发现问题记录组件编号、照片及间隙尺寸。键帽仍留待后续，不包含在133件中。

A11 的三张卡均为 32×60×3 mm，圆坑 Ø26×2 mm，底厚1 mm；凹面朝上打印。卡片外廓、四键齐平高度、左右一体底座和 PCB／FFC 接口保持。A11 已在本地及私有 Fusion 保存并重开核对。

P07 小样已按用户要求撤回，整机模拟装配取代小样步骤。本包没有远程发送打印任务；用时、耗料和无支撑是切片结果，未宣称实物装配或整机功能通过。

![A11 assembly](guide-images/assembly-iso.png)

![2 mm NFC pocket](guide-images/nfc-pocket.png)

![Plate 01](guide-images/Plate01.png)

![Plate 02](guide-images/Plate02.png)

![Plate 03](guide-images/Plate03.png)

![Plate 04](guide-images/Plate04.png)

![Plate 05](guide-images/Plate05.png)

![Plate 06](guide-images/Plate06.png)

![Plate 07](guide-images/Plate07.png)

![Plate 08](guide-images/Plate08.png)

![Plate 09](guide-images/Plate09.png)
