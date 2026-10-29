# R31 控制 PCB 交付包 — 2026 年 10 月 29 日

[English](README.md)

**本次提交给 TA 的文件：**[Team17 R31 增量 ZIP](../../submissions/Team17_R31_B02-QTY1_B05-QTY4_Controls_Incremental_20261029.zip)。只含 B02 Voice A 1 块、B05 按钮／LED 面板 4 块，原生设计及导出丝印均已写入 TEAM17、板号和 R31。本目录原有完整包／源码包保留为更新丝印前的历史快照；此次提交请使用这里链接的增量包。

本包用现成 TL2201EEYA 自锁按钮取代打印锁止机构，并在四块相同面板 PCB 上安装五颗白色贴片状态灯。包含 KiCad 10.0.6 原生设计、加工文件、装配 BOM、PDF、STEP 及实际数字检查记录。可交 TA 审阅；没有下单、制板、焊接、实测或整机外壳验收记录。

状态灯编码、触点／施密特极性、录音冻结及手动重启要求见[操作与指示接口](INTERACTION.zh-CN.md)。这些是固件验收要求，尚未实测。

## 本轮需要制作的板

| 板 | 每台设备的裸板数量 | 尺寸 | 结构 | 加工压缩包 |
|---|---:|---|---|---|
| Voice A R31 | 1 | 60 × 60 mm | 四层铜、1.6 mm FR-4 | `voice-a-fabrication.zip` |
| R31 面板 | 4 | 30 × 30 mm | 双层铜、1.6 mm FR-4 | `panel-fabrication.zip` |

Voice A 铜层顺序为 F.Cu / GND / Power_Signals / B.Cu；面板为 F.Cu / B.Cu。包内含 Gerber、分开的金属化／非金属化 Excellon 钻孔文件，钻孔图及报告位于 `fabrication/`。采用厂家符合层数和成品厚度的常规叠层，本轮没有新增阻抗控制要求。表中数量指每台装机数量，不代表厂家的最低起订量。

主板与 MIC-A 仅作为未修改的接口参考放入原生源码包，不属于本轮新增制板对象。其 PCB、原理图及项目文件与 Prototype 2 源提交 `03ce694616a7f1f797079bf53010b97a1a297e06` 的哈希一致。全部 FFC 连接器的位置、方向和引脚含义保持不变。当前 Voice A 底部为 **TEAM17 / B02 R31 / 20261029**，面板为 **TEAM17 B05 R31**。原生 PCB 除这两处文字外完全不变；增量包清单记录最终源文件哈希和新 CLI 检查。本目录旧导出及压缩包保留此前快照，其审查哈希不对应后续丝印更新。

## 装配和接线

按 [ASSEMBLY_BOM.zh-CN.md](ASSEMBLY_BOM.zh-CN.md) 选择装配变体，不要按默认全装面板图给所有面板装两颗灯。三块槽位面板不装 **D2、Q2、R2、R4、R6**；一块总控面板装两路。总计 **五颗白色 LED、四个自锁按钮**。每块面板 J1 排针装在**背面**，其余已装元件在正面；Voice A 排针在正面。

| 两端按引脚编号一一对应 | 面板 J1 | Voice A J5 / J6 / J7 | Voice A J8，总控 |
|---:|---|---|---|
| 1 | GND | GND | GND |
| 2 | KEY_CONTACT | KEY1 / KEY2 / KEY3 接点 | KEY4 接点 |
| 3 | 5V_LED | 5V_PROTECTED | 5V_PROTECTED |
| 4 | LED_A_EN | SLOT1 / SLOT2 / SLOT3 灯 | POWER_LED_EN |
| 5 | LED_B_EN | GND，空置通道 | REC_LED |

使用四条五芯、一脚对一脚的线束，与现有 FFC 分开。依照**方形 1 脚焊盘**确定方向，不要依据翻板后的视觉左右判断。面板 1 脚位于 PCB 坐标 (70.08, 77) mm，从元件面看引脚从右向左排列。上电前检查线束导通。板级 BOM 不含线缆采购或已制成的线束。

SW1 为 TL2201EEYA：释放时 2–1 导通，锁定时 2–3 导通。2 脚为输入，3 脚接地，1/4/5/6 脚有意悬空。按厂家图和引脚号安装，凸筋面朝面板负 X 侧。从元件面看，D1 阴极 1 脚在左、D2 阴极 1 脚在右。Q1/Q2 为 AO3400A，1 脚栅极、2 脚源极、3 脚漏极。

四页装配 PDF 依次为 F.Fab、B.Fab、F.Silkscreen、B.Silkscreen，统一从正面投影，背面层未镜像。第 3 页最适合查位号，背面安装方向也可看原生三维截图。STEP 以原 PCB (50,50) mm 为 XY 原点，供后续整机 CAD 更新使用，不是打印包。

## 修改内容和检查结果

Voice A 的 J5–J8 改为五针面板接口，R33 为电源灯栅极提供驱动；移除原四颗内部重复指示灯／串联电阻及重复 REC 按钮。原有输入 RC／施密特、复位、调试灯、Hall／音频电路及 FFC 接口保留，R19 为避让 J8 做局部移位。驱动和功耗计算见 [ENGINEERING.zh-CN.md](ENGINEERING.zh-CN.md)。

两块原生板均通过 computer use 在 KiCad PCB Editor 和 3D Viewer 中打开、编辑并检查。加工 Gerber 另行在 Gerber Viewer 中载入，逐层查看全部铜层、正反阻焊／丝印、板框及两组钻孔；三维核对按钮六脚和背面排针。厂家按钮模型的旋转已在 KiCad 中修正，使六个引脚与焊盘对齐；SLOT 1 丝印重叠已修正。PDF 已渲染检查，修正了面板标签挤压引脚号及装配图对比度不足。

| 检查 | 面板 | Voice A |
|---|---:|---:|
| ERC 报告违规 | 0 | 0 |
| 原生 GUI DRC／未布线／原理图一致性 | 0 / 0 / 0 | 0 / 0 / 0 |
| CLI 几何 DRC／未布线 | 0 / 0 | 0 / 0 |
| CLI 原始原理图一致性警告 | 4 | 9 |
| 与导出原理图网表逐脚匹配数量 | 33 | 218 |

CLI 警告原样保留，没有屏蔽：面板 SW1 的 1/4/5/6 脚；Voice A 的 J1 2/24、U2 10/12、U4 1/2、U5 1/2/5 脚。这些脚在原理图明确标为不连接，PCB 对应网络一致。GUI 检查为零，独立网表逐脚比较也一致。这是有意悬空脚上的 CLI／GUI 结果差异，不能写成 CLI 全零；尚未证明具体工具原因。未新增 DRC 豁免。沿用的 ERC 忽略类别为 single-global-label、four-way-junction、simulation-model 和 footprint-filter，没有新增忽略类别。

`validation/` 保存原始报告及原生三维截图；`visual-review.json` 记录检查对象，`native-inputs.sha256.json` 标识原生输入，`SHA256SUMS.json` 标识包内文件。面板原理图最后仅改标签字号，已确认网表电气连接及两块 PCB 哈希不变。

## 打开可编辑工程

解压 `AgentDock-R31-native-source.zip`，保留文件夹结构，在安装标准 KiCad 库的 KiCad 10.0.6 中打开 `AgentDock-R31/pcb/r31/panel/panel.kicad_pro` 或 `.../voice-a/voice-a.kicad_pro`。项目自定义库和厂家模型／数据手册已打包。不要把孤立 PCB 放在其他项目上下文中打开。原生文件优先于图片。

数字检查不等于按钮实物配合、灯光亮度、线束方向、FFC 导通、固件负载功耗或加工良率已验证。五颗 LED 经计算符合原有扩展预算，整机仍需实测电流。接下来按直柱、横梁、直板完成整机 CAD 精简，再考虑后续 prototype。

当前可编辑源文件请打开仓库 `pcb/r31/panel/panel.kicad_pro` 或 `pcb/r31/voice-a/voice-a.kicad_pro`；本目录旧原生源码 ZIP 早于 Team17／B02／B05 丝印更新。

[当前逐针接线表](WIRING.zh-CN.md)覆盖两条 FFC 与四条五芯面板线束；用户确认两条 FFC 尚未下单；[DigiKey 选型](FFC_SELECTION.zh-CN.md)已记录，实测尚未完成。此装配资料不加入 TA 的纯 Gerber ZIP。
