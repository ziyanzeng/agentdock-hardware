# G431 引脚连接计划 — 审查版 R1

[English](../interfaces.md) · [首页](README.md)

2026-09-28。MCU：**STM32G431RBT6，LQFP64**。保留四层 PCB；原理图在一张 A2 图纸分七个功能区域（NFC 分为 6A 信号和 6B 缓冲器电源）。本文件是工程分配建议，不表示实物已验证。

## 范围与决定

- 用户已确认：G431、三个 ELEGOO 28BYJ-48 电机、ULN2003A 驱动功能、三个外接 MFRC522 reader、NTAG215、四层 PCB。
- **已选定 USB4085-GF-A**，适用 USB 2.0 数据及 5V 输入。旧 CAD assignment 使用 USB4085 封装，用户确认学校供货渠道；J2 已移除 DNP。实际领取数量及到货检查单独记录。[GCT 官网](https://gct.co/connector/usb4085)与[2023 PCN](../../components/datasheets/USB4085/USB4085_PCN_20230426.pdf)证明功能适用及封装不变。
- 按用户决定，稳压器、功率开关及保护待团队讨论。现已画 Hall 载板、通用 NFC/Hall 接口候选封装及 SN74LVC125AD 缓冲器；连接器、无源器件的完整采购型号仍待确认。当前供电路径尚未闭合。
- 支持阻容数值和自定义 SWD 排针是工程建议，不等于已采购或团队已确认完整料号。
- 电机控制改到 PC0–PC11，避开原文 PB4/PB6 与 UCPD 的冲突。相位线采用普通 GPIO，由定时器安排序列，不要求十二路专用 PWM。

## 电源与时钟

U1 VDD16/32/48/64、VBAT1 接 `3V3_LOGIC`。本版 VDDA29、VREF+28 也接此电源，固件保持 VREFBUF 关闭。VSS15/31/47/63、VSSA27 接连续公共地。C1–4（100nF）分别紧贴四组 VDD，C5 紧贴 VBAT，C6+C9（100nF+1uF）靠近 VDDA，C7+C10（100nF+1uF）靠近 VREF+，C8（4.7uF）作本地储能。最终耐压、DC bias 和完整料号仍需确认。

计划使用 HSI16/PLL 驱动内核、HSI48+USB CRS 驱动 USB FS。PF0/PF1 暂不连接；要加入 HSE 必须先核对晶体 CL/ESR 与负载电容。不要照搬 F103 的外部 D+ 1.5k 上拉。

后续电源必须先让逻辑启动，再由 MCU 判断 CC。`VBUS_RAW -> 受保护软启动开关 -> 5V_MOTOR` 尚未实现；NFC 受控电源也待补。电机 EN 默认低，固件启动先清零十二路相位输出；仅在持续满足 3A 广告时开启电机支路，失去资格立即关闭。1000–2200uF 是尚未确认的容量建议，最终大电容置于限浪涌之后。当前以三台同时运动/保持和整机持续电流≤2A为工程预算，优先评估降压稳压器；Mac 的实际3A取电许可、温升与压降仍需实测。如果需PD合约，则先另行实现并验证5V协商。详见[供电预算与验证条件](power-feasibility.md)。

## USB-C 连接

J2 A6/B6 → `USB_D_P` → U1 PA12/46；J2 A7/B7 → `USB_D_N` → U1 PA11/45。原文 GPIO 预算处按 D+/D−、PA11/PA12 的列举顺序有歧义，本计划以 ST 引脚表为准。

J2 A5 → `USB_CC1` → PB6/59 **以及** PA9/DBCC1/43；J2 B5 → `USB_CC2` → PB4/57 **以及** PA10/DBCC2/44。CC1 与 CC2 不短接。采用 UCPD sink/dead-battery 方案，不把外部 5.1k 与内部 Rd 并联。固件不能把 PA9/PA10 改为 UART 或输出 GPIO；释放 PB4 的完整 JTAG 功能，同时保留 SWD。

J2 A4/A9/B4/B9 接 `VBUS_RAW`；A1/A12/B1/B12 和屏蔽壳本版接 GND。A8/SBU1、B8/SBU2 不接。屏蔽壳 EMC 策略和保护器件仍需审查。VBUS 检测电路尚未实现；电源方案确定后分配合适的空闲 ADC 引脚，必要时重分配预留的 LED 引脚。USB 布线在 ESD 与厂家阻抗叠层确定前都属于暂定。

## 调试、启动与复位

J1 为**自定义 1×5、2.54mm 排针**，按焊盘编号：1=3V3 VTref，2=SWDIO（PA13/49），3=SWCLK（PA14/50），4=GND，5=NRST（PG10/7）。这既不是旧作业的 2×5 接法，也不是标准 Cortex 排线接口。按调试器信号名逐一接线；VTref 是参考电压，不表示允许反向供电。R1 10k 上拉 NRST，C11 100nF 接地；现已画 SW1 TL1105AF100Q 候选，按下将 NRST 接地。R2 10k 下拉 PB8/BOOT0（61），同时核对 nSWBOOT0/nBOOT0 option bytes 与 NRST 模式。

## 电机通道

三个已购的 **外置 ULN2003AN 模块**分别驱动三个 **28BYJ-48、5V DC** 电机。主板已移除 U2/U3；电机原装五线插头只接自己的驱动板。详见[实物核对与线束说明](motor-interface.md)。

用户已选择 J3/J4/J5 为主板 **1×6、2.54 mm** 排针：1–4 脚为 IN1–IN4，5 脚为 `5V_MOTOR`，6 脚为 `GND`。通用封装仍需完整料号、配对线束和电流额定值确认。远端分接模块四针控制和两针供电；主板编号不能证明被遮挡的模块电源正负位置。

| 控制 | MCU port | LQFP64 pin | 主板排针 | 外置模块 |
|---|---|---|---|---|
| M1 IN1 | PC0 | 8 | J3.1 | 模块 1 IN1 |
| M1 IN2 | PC1 | 9 | J3.2 | 模块 1 IN2 |
| M1 IN3 | PC2 | 10 | J3.3 | 模块 1 IN3 |
| M1 IN4 | PC3 | 11 | J3.4 | 模块 1 IN4 |
| M2 IN1 | PC4 | 22 | J4.1 | 模块 2 IN1 |
| M2 IN2 | PC5 | 23 | J4.2 | 模块 2 IN2 |
| M2 IN3 | PC6 | 38 | J4.3 | 模块 2 IN3 |
| M2 IN4 | PC7 | 39 | J4.4 | 模块 2 IN4 |
| M3 IN1 | PC8 | 40 | J5.1 | 模块 3 IN1 |
| M3 IN2 | PC9 | 41 | J5.2 | 模块 3 IN2 |
| M3 IN3 | PC10 | 52 | J5.3 | 模块 3 IN3 |
| M3 IN4 | PC11 | 53 | J5.4 | 模块 3 IN4 |

每台需要四路相位控制 GPIO，不是 STEP/DIR。保留 R3–R14 的 100kΩ 下拉，复位及电机电源切换前保持输入低。实物仍需验证 3.3V 输入驱动、绕组电流、ULN 压降、相序、回零及温升。模块印有 5–12V 不改变电机铭牌的 5V 额定值。跳帽功能与模块电源正负位置尚未核实，不能将跳帽当作使能输入。

## MCU 全部 64 脚对照

| 封装脚号 | 引脚功能 | 网络 | 其他连接端点 |
|---|---|---|---|
| 1 | VBAT | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
| 2 | PC13 | `NC` | 未连接 / 预留 |
| 3 | PC14 | `NC` | 未连接 / 预留 |
| 4 | PC15 | `NC` | 未连接 / 预留 |
| 5 | PF0 | `NC` | 未连接 / 预留 |
| 6 | PF1 | `NC` | 未连接 / 预留 |
| 7 | PG10 | `NRST` | C11.1, J1.5, R1.2, SW1.1, TP6.1 |
| 8 | PC0 | `M1_IN1` | J3.1, R3.1 |
| 9 | PC1 | `M1_IN2` | J3.2, R4.1 |
| 10 | PC2 | `M1_IN3` | J3.3, R5.1 |
| 11 | PC3 | `M1_IN4` | J3.4, R6.1 |
| 12 | PA0 | `HALL1_RESERVED` | C12.1, R21.2 |
| 13 | PA1 | `HALL2_RESERVED` | C13.1, R22.2 |
| 14 | PA2 | `HALL3_RESERVED` | C14.1, R23.2 |
| 15 | VSS | `GND` | C1.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.1, D2.1, D3.1, D4.1, J1.4, J10.2, J11.2, J12.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, J3.6, J4.6, J5.6, J6.2, J7.2, J8.2, J9.2, R10.2, R11.2, R12.2, R13.2, R14.2, R2.2, R24.2, R25.2, R26.2, R27.2, R28.2, R29.2, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, SW1.2, TP2.1, TP4.1, U4.12, U4.7 |
| 16 | VDD | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
| 17 | PA3 | `VALID_LED_RESERVED` | R34.1 |
| 18 | PA4 | `QUAL_LED_RESERVED` | R32.1 |
| 19 | PA5 | `SPI1_SCK` | J6.3, J7.3, J8.3 |
| 20 | PA6 | `SPI1_MISO` | U4.3, U4.6, U4.8 |
| 21 | PA7 | `SPI1_MOSI` | J6.4, J7.4, J8.4 |
| 22 | PC4 | `M2_IN1` | J4.1, R7.1 |
| 23 | PC5 | `M2_IN2` | J4.2, R8.1 |
| 24 | PB0 | `NFC1_CS_N` | J6.6, R15.2, U4.1 |
| 25 | PB1 | `NFC2_CS_N` | J7.6, R16.2, U4.4 |
| 26 | PB2 | `NFC3_CS_N` | J8.6, R17.2, U4.10 |
| 27 | VSSA | `GND` | C1.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.1, D2.1, D3.1, D4.1, J1.4, J10.2, J11.2, J12.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, J3.6, J4.6, J5.6, J6.2, J7.2, J8.2, J9.2, R10.2, R11.2, R12.2, R13.2, R14.2, R2.2, R24.2, R25.2, R26.2, R27.2, R28.2, R29.2, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, SW1.2, TP2.1, TP4.1, U4.12, U4.7 |
| 28 | VREF+ | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
| 29 | VDDA | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
| 30 | PB10 | `NFC1_RST_N` | J6.7, R24.1 |
| 31 | VSS | `GND` | C1.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.1, D2.1, D3.1, D4.1, J1.4, J10.2, J11.2, J12.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, J3.6, J4.6, J5.6, J6.2, J7.2, J8.2, J9.2, R10.2, R11.2, R12.2, R13.2, R14.2, R2.2, R24.2, R25.2, R26.2, R27.2, R28.2, R29.2, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, SW1.2, TP2.1, TP4.1, U4.12, U4.7 |
| 32 | VDD | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
| 33 | PB11 | `NFC2_RST_N` | J7.7, R25.1 |
| 34 | PB12 | `NFC3_RST_N` | J8.7, R26.1 |
| 35 | PB13 | `NFC1_IRQ_N` | J6.8 |
| 36 | PB14 | `NFC2_IRQ_N` | J7.8 |
| 37 | PB15 | `NFC3_IRQ_N` | J8.8 |
| 38 | PC6 | `M2_IN3` | J4.3, R9.1 |
| 39 | PC7 | `M2_IN4` | J4.4, R10.1 |
| 40 | PC8 | `M3_IN1` | J5.1, R11.1 |
| 41 | PC9 | `M3_IN2` | J5.2, R12.1 |
| 42 | PA8 | `HEARTBEAT_RESERVED` | R33.1 |
| 43 | PA9 | `USB_CC1` | J2.A5 |
| 44 | PA10 | `USB_CC2` | J2.B5 |
| 45 | PA11 | `USB_D_N` | J2.A7, J2.B7 |
| 46 | PA12 | `USB_D_P` | J2.A6, J2.B6 |
| 47 | VSS | `GND` | C1.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.1, D2.1, D3.1, D4.1, J1.4, J10.2, J11.2, J12.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, J3.6, J4.6, J5.6, J6.2, J7.2, J8.2, J9.2, R10.2, R11.2, R12.2, R13.2, R14.2, R2.2, R24.2, R25.2, R26.2, R27.2, R28.2, R29.2, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, SW1.2, TP2.1, TP4.1, U4.12, U4.7 |
| 48 | VDD | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
| 49 | PA13 | `SWDIO` | J1.2 |
| 50 | PA14 | `SWCLK` | J1.3 |
| 51 | PA15 | `NC` | 未连接 / 预留 |
| 52 | PC10 | `M3_IN3` | J5.3, R13.1 |
| 53 | PC11 | `M3_IN4` | J5.4, R14.1 |
| 54 | PC12 | `NC` | 未连接 / 预留 |
| 55 | PD2 | `NC` | 未连接 / 预留 |
| 56 | PB3 | `NC` | 未连接 / 预留 |
| 57 | PB4 | `USB_CC2` | J2.B5 |
| 58 | PB5 | `MOTOR_EN_RESERVED` | 未连接 / 预留 |
| 59 | PB6 | `USB_CC1` | J2.A5 |
| 60 | PB7 | `POWER_FAULT_RESERVED` | 未连接 / 预留 |
| 61 | PB8 | `BOOT0` | R2.1 |
| 62 | PB9 | `NFC_EN_RESERVED` | 未连接 / 预留 |
| 63 | VSS | `GND` | C1.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.1, D2.1, D3.1, D4.1, J1.4, J10.2, J11.2, J12.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, J3.6, J4.6, J5.6, J6.2, J7.2, J8.2, J9.2, R10.2, R11.2, R12.2, R13.2, R14.2, R2.2, R24.2, R25.2, R26.2, R27.2, R28.2, R29.2, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, SW1.2, TP2.1, TP4.1, U4.12, U4.7 |
| 64 | VDD | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |

## NFC 逻辑接口（不是模块实物插针顺序）

J6/J7/J8：1=`3V3_NFC_RESERVED`，2=GND，3=SPI1_SCK，4=SPI1_MOSI，5=对应 reader 的 MISO_RAW，6=CS_N，7=RST_N，8=IRQ_N。连接器与线序确认前不传入 PCB。PA5/19=SCK、PA6/20=MISO、PA7/21=MOSI 用 SPI1 AF5，初始 1MHz。PB0/24、PB1/25、PB2/26 为独立低有效 CS；PB10/30、PB11/33、PB12/34 为复位；PB13/35、PB14/36、PB15/37 为 IRQ（EXTI13/14/15）。Hall 预留 PA0/12、PA1/13、PA2/14，对应 EXTI0/1/2，不和 NFC IRQ 冲突。

待选 74x125 的标准 14-pin 功能计划：reader1 raw MISO→A1/2，CS1→OE1/1，Y1/3→SPI1_MISO；reader2→A2/5，CS2→OE2/4，Y2/6→SPI1_MISO；reader3→A3/9，CS3→OE3/10，Y3/8→SPI1_MISO。VCC14=3.3V、GND7=GND；未用 A4/12 接地、OE4/13 接 VCC、Y4/11 不接。真正放 U4 前必须再按所选厂商和封装核对。禁止直接短接各 reader 的 raw MISO。NFC 支路断电时需要复核 I/O 反灌和 CS 上拉电源。一次只开一个 RF 场，三态缓冲不提供射频隔离。

## 会影响 PCB 的未完成项

确认电源、保护、缓冲器完整料号，落实已选Hall远端电路及最终插座；闭合运行电流和热预算；验证 USB 源资格判断/启动与固件时钟；测量模块、电机机械尺寸；确定安装孔、板框与四层叠层；补大电容和指示灯；完成所有信号与电源网络；重跑 ERC/DRC 并做 3D 装配复核。部分布局不代表可以投板。

## 资料依据

- ST DS12589 Rev 6, LQFP64 pinout and Table 12/13: https://www.st.com/resource/en/datasheet/stm32g431rb.pdf
- ST AN5093, power/clock/reset: https://www.st.com/resource/en/application_note/an5093-getting-started-with-stm32g4-series--hardware-development-boards-stmicroelectronics.pdf
- ST AN5225, sink/dead-battery: https://www.st.com/content/ccc/resource/technical/document/application_note/group1/38/94/1d/41/0e/ba/49/21/DM00536349/files/DM00536349.pdf/jcr%3Acontent/translations/en.DM00536349.pdf
- TI ULN2003A: ../components/datasheets/ULN2003A/uln2003a.pdf
- TI SN74LVC125A (candidate): ../components/datasheets/74LVC125A/sn74lvc125a.pdf
- NXP MFRC522 IC: ../components/datasheets/MFRC522/MFRC522.pdf
- GCT USB4085: https://gct.co/connector/usb4085
- Prior course workflow: ../CAD-Assignment/stm32-cad-guide-zh.md

## R1 实体布局更新

PCB 现按 50 × 100 mm 布置，逻辑引脚／网络分配保持不变。J2 使用 CAD-assignment 同款未修改标准 `Connector_USB:USB_C_Receptacle_GCT_USB4085` 封装，定制 USB 库已删除；两条板边丝印警告按用户明确要求逐项忽略并记录。USB4085-GF-A 已选定，取消 DNP。板边对齐关系见机械目录说明。

测试点均为 1 脚：TP1=`VBUS_RAW`、TP2=`GND`、TP3=`3V3_LOGIC`、TP4=`GND`、TP5=`5V_MOTOR`、TP6=`NRST`。详见[线宽与探测说明](routing-widths.md)。

## 已下单外接传感器 — 2026-09-28

用户确认已选定并下单HiLetgo B07VLDSYRW读卡板和DRV5023AJELPGMQ1 Hall。三块外接读卡板使用J6–J8；三块远端Hall探头接J9–J11，1=3V3_LOGIC、2=GND、3=HALLx_RAW，经220Ω到PA0/PA1/PA2；原生插座、上拉/滤波和探头板已画入。已接受启动回零后按标定步数定位。见[探头电路、NFC逐针线束和恢复流程](remote-sensors.md)。


本次 NFC、Hall 与简单外围的准确器件/接线状态见[实施记录](sensor-implementation.md)。电源选型继续待团队讨论。
