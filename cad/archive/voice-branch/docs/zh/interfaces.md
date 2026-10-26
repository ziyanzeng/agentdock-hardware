# 电气接口约定 — v0.1.0 LDO

[English](../interfaces.md) · [版本](../../releases/v0.1.0/README.zh-CN.md) · [易读原理图](../../pcb/agentslot_g431_readability_improvement.kicad_sch)

STM32G431RBT6、LQFP64，60×100 mm 四层板。本文根据提升后的源工程及独立实体引脚预期核对。`_RESERVED` 后缀保留为标识，不表示电路未画；通用连接器/LED 的完整料号、线束方向与实测仍待确认。

## 电源、启动和调试

USB `VBUS_RAW` → LM74700/Q1 防回灌（`VBUS_IDEAL`）→ TPS259630 eFuse（`5V_PROTECTED`）。LDL1117S33R 产生 `3V3_LOGIC`；TPS2553 产生 `5V_MOTOR`；TPS22918 控制 `3V3_NFC_RESERVED`。已包含 TVS/ESD、储能/软启动及 VBUS 检测。PA15/51 现为 `VBUS_PRESENT`，不是 NC。PB5 控制电机使能，PB9 控制 NFC，PB7 接 `POWER_FAULT_RESERVED`。供电资格确认前保持负载关闭，见[电源推算](../../archive/proposals/power-options/engineering.zh-CN.md)及[状态](STATUS.md)。LDO 暂按持续不超过 0.2 A 审阅，需温升验证；Mac 实际供电许可尚未测量。

VDD16/32/48/64、VBAT1、VDDA29、VREF+28 用 `3V3_LOGIC`；VSS15/31/47/63、VSSA27 接公共地。此接法保持 VREFBUF 禁用。C1–C10 为局部去耦。时钟计划 HSI16/PLL 与 USB HSI48/CRS，PF0/PF1 未使用；固件时钟和启动行为没有因版本发布而通过实测。

J1 为自定义 1×5 SWD：VTref、SWDIO、SWCLK、GND、NRST，不是标准 Cortex 排线定义。VTref 不表示允许调试器反向供电。R1/C11/SW1 构成复位支持，R2 下拉 BOOT0；option bytes 须符合启动/复位意图。

## USB-C

A6/B6 → `USB_D_P` → PA12/46；A7/B7 → `USB_D_N` → PA11/45。数据 ESD 为 U9。新版主路径平面长度差 **0.041421 mm**，各一个过孔，没有蛇形补长；叠层/阻抗及枚举仍待验证。[布线证据](../../archive/proposals/power-options/option-b-ldo/review/usb-layout-improvement/README.zh-CN.md)

A5/CC1 接 PB6/UCPD_CC1（59）及 PA9/DBCC1（43）；B5/CC2 接 PB4/UCPD_CC2（57）及 PA10/DBCC2（44）。两网独立，U10 保护，使用 MCU 内部 sink/dead-battery Rd，不能理解为悬空。不要在已启用内部 Rd 时并联外部 5.1 kΩ。固件衔接时保留 Rd，不把 PA9/PA10 当输出 GPIO；释放 PB4 的完整 JTAG 功能并保留 SWD。A4/A9/B4/B9 接 VBUS_RAW，地脚及外壳接 GND，SBU1/2 不接。

## 电机通道

J3–J5 各带四路相位 GPIO、受控 5 V 和地，接**外置 ULN2003 板**。R3–R14 为 100 kΩ 下拉；接口是 IN1–IN4，不是 STEP/DIR。使能供电前清零相位，核对到货模组电源极性、3.3 V 控制响应及相序。模组印 5–12 V 不表示 5 V 电机可接 12 V。

## NFC 读卡器

J6–J8 接 HiLetgo 读卡器，主板顺序不同于模组印刷顺序，必须按标签交叉接线，不能默认直通。SPI1 用 PA5/PA6/PA7，初始 1 MHz。U4 SN74LVC125AD 用各路低有效 CS 控制原始 MISO 的输出使能，不直接并联模组原始 MISO。U4 由受控 NFC 电源供电；核对掉电行为，同一时间只开一个射频场。

J6/J7/J8 的 7 号脚分别由 PB10/PB11/PB12 控制。R24–R26 保留 **100 kΩ 弱下拉**，不是直接接地。固件推挽 LOW 复位、HIGH 工作；模组内部上拉可能改变被动默认电平。制板前确认已购板的偏置、主动复位及掉电重启。[复位决策和原厂依据](../../archive/proposals/power-options/option-b-ldo/review/usb-layout-improvement/nfc-reset-decision.zh-CN.md)

## 远端 Hall 探头

J9–J11 提供 3.3 V、GND、OUT 给三个远端 Hall 探头。每探头有 DRV5023AJELPGMQ1、100 nF 去耦和接口。主板 R18–R20 用 4.7 kΩ 上拉开漏信号，R21–R23 用 220 Ω 串联到 PA0/PA1/PA2。C12–C14 为可选 1 nF 滤波，默认 **DNP 不装**；ESD 在主板。单颗磁铁标零位，采用启动回零后按校准步数定位，不能静止识别任意翻页。[探头及恢复方案](remote-sensors.md)

## 主板接口表

| 主板接口 | 按焊盘编号排列的网络 |
|---|---|
| J1 | 1=`3V3_LOGIC`; 2=`SWDIO`; 3=`SWCLK`; 4=`GND`; 5=`NRST` |
| J3 | 1=`M1_IN1`; 2=`M1_IN2`; 3=`M1_IN3`; 4=`M1_IN4`; 5=`5V_MOTOR`; 6=`GND` |
| J4 | 1=`M2_IN1`; 2=`M2_IN2`; 3=`M2_IN3`; 4=`M2_IN4`; 5=`5V_MOTOR`; 6=`GND` |
| J5 | 1=`M3_IN1`; 2=`M3_IN2`; 3=`M3_IN3`; 4=`M3_IN4`; 5=`5V_MOTOR`; 6=`GND` |
| J6 | 1=`3V3_NFC_RESERVED`; 2=`GND`; 3=`SPI1_SCK`; 4=`SPI1_MOSI`; 5=`NFC1_MISO_RAW`; 6=`NFC1_CS_N`; 7=`NFC1_RST_N`; 8=`NFC1_IRQ_N` |
| J7 | 1=`3V3_NFC_RESERVED`; 2=`GND`; 3=`SPI1_SCK`; 4=`SPI1_MOSI`; 5=`NFC2_MISO_RAW`; 6=`NFC2_CS_N`; 7=`NFC2_RST_N`; 8=`NFC2_IRQ_N` |
| J8 | 1=`3V3_NFC_RESERVED`; 2=`GND`; 3=`SPI1_SCK`; 4=`SPI1_MOSI`; 5=`NFC3_MISO_RAW`; 6=`NFC3_CS_N`; 7=`NFC3_RST_N`; 8=`NFC3_IRQ_N` |
| J9 | 1=`3V3_LOGIC`; 2=`GND`; 3=`HALL1_RAW` |
| J10 | 1=`3V3_LOGIC`; 2=`GND`; 3=`HALL2_RAW` |
| J11 | 1=`3V3_LOGIC`; 2=`GND`; 3=`HALL3_RAW` |
| J12 | 1=`VALID_LED_A`; 2=`GND` |

TP1=VBUS_RAW，TP2=GND，TP3=3V3_LOGIC，TP4=GND，TP5=5V_MOTOR，TP6=NRST。六个均为 4×4 mm 方形裸铜。

## MCU 完整引脚表

| 引脚 | 功能 | 网络 | 其他端点 |
|---|---|---|---|
| 1 | VBAT | `3V3_LOGIC` | 公共电源/地；见原理图 |
| 2 | PC13 | `NC` | 未连接 |
| 3 | PC14 | `NC` | 未连接 |
| 4 | PC15 | `NC` | 未连接 |
| 5 | PF0 | `NC` | 未连接 |
| 6 | PF1 | `NC` | 未连接 |
| 7 | PG10 | `NRST` | C11.1, J1.5, R1.2, SW1.1, TP6.1 |
| 8 | PC0 | `M1_IN1` | J3.1, R3.1 |
| 9 | PC1 | `M1_IN2` | J3.2, R4.1 |
| 10 | PC2 | `M1_IN3` | J3.3, R5.1 |
| 11 | PC3 | `M1_IN4` | J3.4, R6.1 |
| 12 | PA0 | `HALL1_RESERVED` | C12.1, R21.2 |
| 13 | PA1 | `HALL2_RESERVED` | C13.1, R22.2 |
| 14 | PA2 | `HALL3_RESERVED` | C14.1, R23.2 |
| 15 | VSS | `GND` | 公共电源/地；见原理图 |
| 16 | VDD | `3V3_LOGIC` | 公共电源/地；见原理图 |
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
| 27 | VSSA | `GND` | 公共电源/地；见原理图 |
| 28 | VREF+ | `3V3_LOGIC` | 公共电源/地；见原理图 |
| 29 | VDDA | `3V3_LOGIC` | 公共电源/地；见原理图 |
| 30 | PB10 | `NFC1_RST_N` | J6.7, R24.1 |
| 31 | VSS | `GND` | 公共电源/地；见原理图 |
| 32 | VDD | `3V3_LOGIC` | 公共电源/地；见原理图 |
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
| 43 | PA9 | `USB_CC1` | J2.A5, U10.3 |
| 44 | PA10 | `USB_CC2` | J2.B5, U10.5 |
| 45 | PA11 | `USB_D_N` | J2.A7, J2.B7, U9.5 |
| 46 | PA12 | `USB_D_P` | J2.A6, J2.B6, U9.3 |
| 47 | VSS | `GND` | 公共电源/地；见原理图 |
| 48 | VDD | `3V3_LOGIC` | 公共电源/地；见原理图 |
| 49 | PA13 | `SWDIO` | J1.2 |
| 50 | PA14 | `SWCLK` | J1.3 |
| 51 | PA15 | `VBUS_PRESENT` | U13.4 |
| 52 | PC10 | `M3_IN3` | J5.3, R13.1 |
| 53 | PC11 | `M3_IN4` | J5.4, R14.1 |
| 54 | PC12 | `NC` | 未连接 |
| 55 | PD2 | `NC` | 未连接 |
| 56 | PB3 | `NC` | 未连接 |
| 57 | PB4 | `USB_CC2` | J2.B5, U10.5 |
| 58 | PB5 | `MOTOR_EN_RESERVED` | R41.1, U7.3 |
| 59 | PB6 | `USB_CC1` | J2.A5, U10.3 |
| 60 | PB7 | `POWER_FAULT_RESERVED` | R40.2, U5.6, U7.4 |
| 61 | PB8 | `BOOT0` | R2.1 |
| 62 | PB9 | `NFC_EN_RESERVED` | R43.1, U8.3 |
| 63 | VSS | `GND` | 公共电源/地；见原理图 |
| 64 | VDD | `3V3_LOGIC` | 公共电源/地；见原理图 |

## 剩余验证

制板前核对配对件及电流额定值、供电资格、LDO/驱动温升、浪涌/压降、NFC 实物行为、Hall 磁场余量、外壳及阻抗叠层。原生检查和版本确认不能替代这些测量。本文已审阅引脚表替代原规格中的旧冲突；原厂资料详见版本及电源推算文档链接。
