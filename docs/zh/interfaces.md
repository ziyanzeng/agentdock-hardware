# G431 引脚连接计划 — 审查版 R1

[English](../interfaces.md) · [首页](README.md)

2026-09-27。MCU：**STM32G431RBT6，LQFP64**。保留四层 PCB；原理图在一张 A2 图纸分六个功能区域。本文件是工程分配建议，不表示实物已验证。

## 范围与决定

- 用户已确认：G431、三个 ELEGOO 28BYJ-48 电机、ULN2003A 驱动功能、三个外接 MFRC522 reader、NTAG215、四层 PCB。
- 旧 CAD assignment 的 USB 封装系列确为 USB4085。USB4085-GF-A 仍是**待确认候选**；J2 在审查图中标 DNP，表示尚未放行选型，DNP 不是可运行方案。
- 未确定的 LDO、高边开关、ESD/TVS、Hall、最终电机/NFC 插座和 MISO 缓冲器封装先跳过；连接需求保留。当前供电路径尚未闭合。
- 支持阻容数值和自定义 SWD 排针是工程建议，不等于已采购或团队已确认完整料号。
- 电机控制改到 PC0–PC11，避开原文 PB4/PB6 与 UCPD 的冲突。相位线采用普通 GPIO，由定时器安排序列，不要求十二路专用 PWM。

## 电源与时钟

U1 VDD16/32/48/64、VBAT1 接 `3V3_LOGIC`。本版 VDDA29、VREF+28 也接此电源，固件保持 VREFBUF 关闭。VSS15/31/47/63、VSSA27 接连续公共地。C1–4（100nF）分别紧贴四组 VDD，C5 紧贴 VBAT，C6+C9（100nF+1uF）靠近 VDDA，C7+C10（100nF+1uF）靠近 VREF+，C8（4.7uF）作本地储能。最终耐压、DC bias 和完整料号仍需确认。

计划使用 HSI16/PLL 驱动内核、HSI48+USB CRS 驱动 USB FS。PF0/PF1 暂不连接；要加入 HSE 必须先核对晶体 CL/ESR 与负载电容。不要照搬 F103 的外部 D+ 1.5k 上拉。

后续电源必须先让逻辑启动，再由 MCU 判断 CC。`VBUS_RAW -> 受保护软启动开关 -> 5V_MOTOR` 尚未实现；NFC 受控电源也待补。电机 EN 默认低，固件启动先清零十二路相位输出；仅在持续满足 3A 广告时开启电机支路，失去资格立即关闭。1000–2200uF 大电容放在限浪涌之后。总负载、LDO 热耗散、USB 启动电流与故障行为须在连接主机前闭合。

## USB-C 连接

J2 A6/B6 → `USB_D_P` → U1 PA12/46；J2 A7/B7 → `USB_D_N` → U1 PA11/45。原文 GPIO 预算处按 D+/D−、PA11/PA12 的列举顺序有歧义，本计划以 ST 引脚表为准。

J2 A5 → `USB_CC1` → PB6/59 **以及** PA9/DBCC1/43；J2 B5 → `USB_CC2` → PB4/57 **以及** PA10/DBCC2/44。CC1 与 CC2 不短接。采用 UCPD sink/dead-battery 方案，不把外部 5.1k 与内部 Rd 并联。固件不能把 PA9/PA10 改为 UART 或输出 GPIO；释放 PB4 的完整 JTAG 功能，同时保留 SWD。

J2 A4/A9/B4/B9 接 `VBUS_RAW`；A1/A12/B1/B12 和屏蔽壳本版接 GND。A8/SBU1、B8/SBU2 不接。屏蔽壳 EMC 策略和保护器件仍需审查。VBUS 检测电路尚未实现；电源方案确定后分配合适的空闲 ADC 引脚，必要时重分配预留的 LED 引脚。USB 布线在 ESD 与厂家阻抗叠层确定前都属于暂定。

## 调试、启动与复位

J1 为**自定义 1×5、2.54mm 排针**，按焊盘编号：1=3V3 VTref，2=SWDIO（PA13/49），3=SWCLK（PA14/50），4=GND，5=NRST（PG10/7）。这既不是旧作业的 2×5 接法，也不是标准 Cortex 排线接口。按调试器信号名逐一接线；VTref 是参考电压，不表示允许反向供电。R1 10k 上拉 NRST，C11 100nF 接地；待定按钮按下将 NRST 接地。R2 10k 下拉 PB8/BOOT0（61），同时核对 nSWBOOT0/nBOOT0 option bytes 与 NRST 模式。

## 电机通道

ULN 输入1–7 对应输出16–10。两颗 COM/9 接 **5V_MOTOR**，不能接逻辑 3.3V；GND/8 接公共地。U3 未用输入6/7 接地，未用输出11/10 悬空。不能照搬 L293D 双极 H 桥接法。

J3/J4/J5 是逻辑线束：1=5V 公共端，2–5=相位1–4。最终极性插座、封装和实物绕组线序未核实，暂不传入 PCB。需要用已购电机测公共端、各绕组、实际顺序、减速比、电流、ULN 压降和温升。已有 TS-24BYJ48A-25 PDF 不算 ELEGOO 电机的准确资料。

| Motor phase / 电机相位 | MCU port | LQFP64 pin | Driver input → output | Harness pin |
|---|---|---|---|---|
| M1 phase1 | PC0 | 8 | U2.1 → U2.16 | J3.2 |
| M1 phase2 | PC1 | 9 | U2.2 → U2.15 | J3.3 |
| M1 phase3 | PC2 | 10 | U2.3 → U2.14 | J3.4 |
| M1 phase4 | PC3 | 11 | U2.4 → U2.13 | J3.5 |
| M2 phase1 | PC4 | 22 | U2.5 → U2.12 | J4.2 |
| M2 phase2 | PC5 | 23 | U2.6 → U2.11 | J4.3 |
| M2 phase3 | PC6 | 38 | U2.7 → U2.10 | J4.4 |
| M2 phase4 | PC7 | 39 | U3.1 → U3.16 | J4.5 |
| M3 phase1 | PC8 | 40 | U3.2 → U3.15 | J5.2 |
| M3 phase2 | PC9 | 41 | U3.3 → U3.14 | J5.3 |
| M3 phase3 | PC10 | 52 | U3.4 → U3.13 | J5.4 |
| M3 phase4 | PC11 | 53 | U3.5 → U3.12 | J5.5 |

## MCU 全部 64 脚对照

| 封装脚号 | 引脚功能 | 网络 | 其他连接端点 |
|---|---|---|---|
| 1 | VBAT | `3V3_LOGIC` | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, J1.1, R1.1, R15.1, R16.1, R17.1 |
| 2 | PC13 | `NC` | 不连接 / 预留 |
| 3 | PC14 | `NC` | 不连接 / 预留 |
| 4 | PC15 | `NC` | 不连接 / 预留 |
| 5 | PF0 | `NC` | 不连接 / 预留 |
| 6 | PF1 | `NC` | 不连接 / 预留 |
| 7 | PG10 | `NRST` | J1.5, R1.2, C11.1 |
| 8 | PC0 | `M1_IN1` | U2.1, R3.1 |
| 9 | PC1 | `M1_IN2` | U2.2, R4.1 |
| 10 | PC2 | `M1_IN3` | U2.3, R5.1 |
| 11 | PC3 | `M1_IN4` | U2.4, R6.1 |
| 12 | PA0 | `HALL1_RESERVED` | 不连接 / 预留 |
| 13 | PA1 | `HALL2_RESERVED` | 不连接 / 预留 |
| 14 | PA2 | `HALL3_RESERVED` | 不连接 / 预留 |
| 15 | VSS | `GND` | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J1.4, C11.2, R2.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, U2.8, U3.6, U3.7, U3.8, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, R10.2, R11.2, R12.2, R13.2, R14.2, J6.2, J7.2, J8.2 |
| 16 | VDD | `3V3_LOGIC` | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, J1.1, R1.1, R15.1, R16.1, R17.1 |
| 17 | PA3 | `VALID_LED_RESERVED` | 不连接 / 预留 |
| 18 | PA4 | `QUAL_LED_RESERVED` | 不连接 / 预留 |
| 19 | PA5 | `SPI1_SCK` | J6.3, J7.3, J8.3 |
| 20 | PA6 | `SPI1_MISO` | 不连接 / 预留 |
| 21 | PA7 | `SPI1_MOSI` | J6.4, J7.4, J8.4 |
| 22 | PC4 | `M2_IN1` | U2.5, R7.1 |
| 23 | PC5 | `M2_IN2` | U2.6, R8.1 |
| 24 | PB0 | `NFC1_CS_N` | J6.6, R15.2 |
| 25 | PB1 | `NFC2_CS_N` | J7.6, R16.2 |
| 26 | PB2 | `NFC3_CS_N` | J8.6, R17.2 |
| 27 | VSSA | `GND` | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J1.4, C11.2, R2.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, U2.8, U3.6, U3.7, U3.8, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, R10.2, R11.2, R12.2, R13.2, R14.2, J6.2, J7.2, J8.2 |
| 28 | VREF+ | `3V3_LOGIC` | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, J1.1, R1.1, R15.1, R16.1, R17.1 |
| 29 | VDDA | `3V3_LOGIC` | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, J1.1, R1.1, R15.1, R16.1, R17.1 |
| 30 | PB10 | `NFC1_RST_N` | J6.7 |
| 31 | VSS | `GND` | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J1.4, C11.2, R2.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, U2.8, U3.6, U3.7, U3.8, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, R10.2, R11.2, R12.2, R13.2, R14.2, J6.2, J7.2, J8.2 |
| 32 | VDD | `3V3_LOGIC` | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, J1.1, R1.1, R15.1, R16.1, R17.1 |
| 33 | PB11 | `NFC2_RST_N` | J7.7 |
| 34 | PB12 | `NFC3_RST_N` | J8.7 |
| 35 | PB13 | `NFC1_IRQ_N` | J6.8 |
| 36 | PB14 | `NFC2_IRQ_N` | J7.8 |
| 37 | PB15 | `NFC3_IRQ_N` | J8.8 |
| 38 | PC6 | `M2_IN3` | U2.7, R9.1 |
| 39 | PC7 | `M2_IN4` | U3.1, R10.1 |
| 40 | PC8 | `M3_IN1` | U3.2, R11.1 |
| 41 | PC9 | `M3_IN2` | U3.3, R12.1 |
| 42 | PA8 | `HEARTBEAT_RESERVED` | 不连接 / 预留 |
| 43 | PA9 | `USB_CC1` | J2.A5 |
| 44 | PA10 | `USB_CC2` | J2.B5 |
| 45 | PA11 | `USB_D_N` | J2.A7, J2.B7 |
| 46 | PA12 | `USB_D_P` | J2.A6, J2.B6 |
| 47 | VSS | `GND` | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J1.4, C11.2, R2.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, U2.8, U3.6, U3.7, U3.8, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, R10.2, R11.2, R12.2, R13.2, R14.2, J6.2, J7.2, J8.2 |
| 48 | VDD | `3V3_LOGIC` | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, J1.1, R1.1, R15.1, R16.1, R17.1 |
| 49 | PA13 | `SWDIO` | J1.2 |
| 50 | PA14 | `SWCLK` | J1.3 |
| 51 | PA15 | `NC` | 不连接 / 预留 |
| 52 | PC10 | `M3_IN3` | U3.4, R13.1 |
| 53 | PC11 | `M3_IN4` | U3.5, R14.1 |
| 54 | PC12 | `NC` | 不连接 / 预留 |
| 55 | PD2 | `NC` | 不连接 / 预留 |
| 56 | PB3 | `NC` | 不连接 / 预留 |
| 57 | PB4 | `USB_CC2` | J2.B5 |
| 58 | PB5 | `MOTOR_EN_RESERVED` | 不连接 / 预留 |
| 59 | PB6 | `USB_CC1` | J2.A5 |
| 60 | PB7 | `POWER_FAULT_RESERVED` | 不连接 / 预留 |
| 61 | PB8 | `BOOT0` | R2.1 |
| 62 | PB9 | `NFC_EN_RESERVED` | 不连接 / 预留 |
| 63 | VSS | `GND` | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, J1.4, C11.2, R2.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, U2.8, U3.6, U3.7, U3.8, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, R10.2, R11.2, R12.2, R13.2, R14.2, J6.2, J7.2, J8.2 |
| 64 | VDD | `3V3_LOGIC` | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, J1.1, R1.1, R15.1, R16.1, R17.1 |

## NFC 逻辑接口（不是模块实物插针顺序）

J6/J7/J8：1=`3V3_NFC_RESERVED`，2=GND，3=SPI1_SCK，4=SPI1_MOSI，5=对应 reader 的 MISO_RAW，6=CS_N，7=RST_N，8=IRQ_N。连接器与线序确认前不传入 PCB。PA5/19=SCK、PA6/20=MISO、PA7/21=MOSI 用 SPI1 AF5，初始 1MHz。PB0/24、PB1/25、PB2/26 为独立低有效 CS；PB10/30、PB11/33、PB12/34 为复位；PB13/35、PB14/36、PB15/37 为 IRQ（EXTI13/14/15）。Hall 预留 PA0/12、PA1/13、PA2/14，对应 EXTI0/1/2，不和 NFC IRQ 冲突。

待选 74x125 的标准 14-pin 功能计划：reader1 raw MISO→A1/2，CS1→OE1/1，Y1/3→SPI1_MISO；reader2→A2/5，CS2→OE2/4，Y2/6→SPI1_MISO；reader3→A3/9，CS3→OE3/10，Y3/8→SPI1_MISO。VCC14=3.3V、GND7=GND；未用 A4/12 接地、OE4/13 接 VCC、Y4/11 不接。真正放 U4 前必须再按所选厂商和封装核对。禁止直接短接各 reader 的 raw MISO。NFC 支路断电时需要复核 I/O 反灌和 CS 上拉电源。一次只开一个 RF 场，三态缓冲不提供射频隔离。

## 会影响 PCB 的未完成项

确认电源、保护、Hall、缓冲器完整料号及最终插座；闭合运行电流和热预算；验证 USB 源资格判断/启动与固件时钟；测量模块、电机机械尺寸；确定安装孔、板框与四层叠层；补大电容和指示灯；完成所有信号与电源网络；重跑 ERC/DRC 并做 3D 装配复核。部分布局不代表可以投板。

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

PCB 现按 50 × 100 mm 布置，逻辑引脚／网络分配保持不变。J2 使用项目本地 `AgentDock:USB_C_Receptacle_GCT_USB4085_BoardEdge` 封装，仅从 KiCad USB4085 封装删除板外丝印；仍是候选／DNP。板边对齐关系见机械目录说明。
