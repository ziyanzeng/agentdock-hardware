# USB 布局修正与 NFC 复位说明

**NFC 深度复核：**[制板前复位设计决定](nfc-reset-decision.zh-CN.md)，包含芯片时序、STM32 电平裕量、固件顺序及**PCB 下单前**用已购模组完成的验证。[当前原理图 PDF](agentslot_g431_readability_improvement.pdf) · [SVG](agentslot_g431_readability_improvement.svg)。

[LDO 方案](../../README.zh-CN.md) · [English](README.md) · [PCB](../../pcb/agentslot_g431.kicad_pcb) · [DRC](drc.json) · [测量数据](measurements.json) · [之前的 TA 核对](../ta-usb-nfc/README.zh-CN.md)

更新于 2026-09-29。本次只修改 **Option B LDO**，更新之前 USB 布线问题的处理状态，尚不构成制板批准。基线与 Buck 方案未改；已有的手工丝印修改已保留。

## 修改内容

把 USB 数据线 ESD 器件 U9 移到插座与 MCU 之间，把 C29 移到 U13 旁边，腾出通向 U1.45/46 的直线区域。局部调整 CC2、VBUS_PRESENT、5V_PROTECTED 及供电／接地引出线，保持原有网络含义。60 × 100 mm 板框、接口位置、元件型号和所有焊盘对应的网络均不变。

D+、D− 从插座 A 面触点到 MCU 的主路径各使用一个通孔过孔，从 B.Cu 换到 F.Cu。两条路径均向 MCU 前进，**没有蛇形线或为了补长度而增加的回环**。最后 **10.975 mm** 在 F.Cu 平行直行，线宽 0.25 mm、边缘间距 0.25 mm。插座交叉和 ESD 局部引出段仍有分离，不能称为全程均匀耦合。

| 平面中心线测量 | 修改前 D+ | 修改前 D− | 修改后 D+ | 修改后 D− |
| --- | ---: | ---: | ---: | ---: |
| J2 A 面触点 → MCU | 19.816 mm | 28.461 mm | **19.540 mm** | **19.582 mm** |
| J2 B 面触点 → MCU | 21.518 mm | 30.163 mm | 21.242 mm | 21.284 mm |
| 同极性 A↔B 触点桥接 | 1.702 mm | 1.702 mm | 1.702 mm | 1.702 mm |
| ESD 支路，分支处 → 焊盘中心 | 3.273 mm* | 5.803 mm* | 0.969 mm | 0.688 mm |

主路径长度差从 **8.645 mm 降到 0.041 mm**。测量沿真实连接路径到 MCU 焊盘中心，不是把同一网络的全部支路长度相加；不含过孔筒、插座和芯片封装内部。*之前 ESD 数据量到焊盘接触处，新的数据量到中心，对新短支路较保守。* 原有同极性触点桥接分别保留在 B.Cu（D+）和 Power_Signals（D−）。

![USB 各铜层路径：蓝色 D+，橘红色 D−](usb-routing-layers.png)

通用电源主干保持 1 mm、USB 数据线保持 0.25 mm。改变的 0.5 mm 局部逻辑供电和细间距接地／ESD 引出段，逐条记入 [routing-policy.json](../../pcb/routing-policy.json)，未增加 DRC 排除项。

## 检查结果及边界

- 正式 LDO 工程路径执行 KiCad 10.0.6 检查：**0 个 DRC 错误、0 条未连接、0 个原理图一致性问题**。仍显示原有两条 J2 丝印跨板边 warning。
- 所有焊盘网络、U9/C29 以外的封装位置均与修改前一致；铜线 UUID 对比将修改限制在 [变更清单](change-manifest.json) 内。
- 已用 computer use 重新打开准确的 LDO PCB，检查整板、USB/ESD/C29 局部及 GND 层。F.Cu 直行段下方未见地平面割裂；仍存在过孔避让孔和插座局部换层。视觉检查不等于电磁仿真。
- 两份原理图仅改说明文字，其他所有电气 S-expression 对象与改注释前完全相同；本目录包含原生 ERC 报告。
- 仍需结合板厂实际叠层检查 90 Ω 差分阻抗和换层回流，并测试 USB 接入／通信。长度接近不代表 USB 合规，也不代表可直接制板。

`verification.json` 用哈希绑定本次文件和报告。旧 `review/relayout/` 图片及 `proposals/power-options/verification.json` 仅代表其历史快照，不代表这次 USB 新几何。

## NFC：你提供的资料说明了什么

[SunFounder MFRC522 模组说明第 3 页](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5531/4411_CN0090%20other%20related%20document%20%281%29.pdf)把 RST 接到 GPIO25。它是应用接线图，不是你购买的 HiLetgo 模组内部电阻原理图：支持 GPIO 主动控制的结论，但不能确定收到的模组内部复位偏置。

[NXP MFRC522 Table 3 / §8.6.1](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf)定义 NRSTPD 低电平为硬件掉电状态；正常运行需要高电平，上升沿释放复位。芯片上这是第 6 脚，主板排针上的 RST 是第 7 脚。

| 主板复位网络 | MCU 输出 | 现有弱偏置 |
| --- | --- | --- |
| J6.7 / NFC1_RST_N | PB10 / U1.30 | R24，100 kΩ 下拉到 GND |
| J7.7 / NFC2_RST_N | PB11 / U1.33 | R25，100 kΩ 下拉到 GND |
| J8.7 / NFC3_RST_N | PB12 / U1.34 | R26，100 kΩ 下拉到 GND |

这些信号都由 GPIO 控制，没有直接短接地。MCU 推挽输出 3.3 V 高电平时，每个 100 kΩ 电阻仅消耗 33 µA。**工作期间不能一直输出低电平。** 本次保留独立 GPIO 控制与现有电阻，不根据应用图就直接改成强上拉。模组内部上拉可能使“被动默认低”不成立，应在制板前用已购模组确认。详细决定保留 100 kΩ，依靠主动 GPIO 控制，不依靠保证被动 LOW。

建议固件顺序：NFC 电源保持关闭 → MCU 将各路 RST 配置为低 → 开启读卡器电源并等待稳定 → 各路 RST 拉高，等待振荡器启动，再初始化／读卡。关电前 RST 拉低，并按既有要求处理全部接口信号，避免反向供电。本次 PCB 改动没有实现固件，也没有完成实测。

两份 LDO 原理图现在都明确写出 **LOW = reset、HIGH = run**、100 kΩ 属于弱偏置，并解释 USB-C 内部 Rd／UCPD 初始化衔接。没有改变复位电阻、接口引脚或 CC 拓扑。线束必须按信号名称接线，不能假设主板排针顺序与所有厂商的模组排针顺序一致。

## 剩余核对项

- [ ] 确定板厂叠层，检查差分阻抗与回流路径。
- [ ] 测试冷接入、MCU 复位、C-to-C 两个插入方向及数据通信。
- [ ] 核实三块已购模组的 RST 偏置，测量指令低／高电平。
- [ ] 测试三路独立初始化及共享电源循环后的恢复。
