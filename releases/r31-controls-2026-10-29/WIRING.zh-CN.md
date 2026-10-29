# R31 逐针接线与实际线材记录

[English](WIRING.md)

从当前保存的四种 PCB 读取 60 对针脚：两条 FFC 共 40 对，四条面板线束共 20 对。连接器位置、方向和针序未修改；这不是实物通断或已到货线材的验收。

[机器可读映射与源文件哈希](wiring-map.json) · [待测通断记录 CSV](wiring-continuity.csv)

## 两条 FFC

主板 J13—Voice A J1 为 30 芯、0.5 mm 间距；Voice A J9—MIC-A J1 为 10 芯、0.5 mm 间距。逐根导体必须保持表中的同号连接。用户确认两条线均未下单；GCT 选型及当前走线假设见 [FFC 选型](FFC_SELECTION.zh-CN.md)。

旧记录提出异面触点候选；同面线配合当前接口存在针序反向风险。先脱离电路板确认线材导体身份，再按连接器针号确认安装方向，不能靠折线形状判断。多根 GND 在板上已相连，插着板测通断不能单独证明每根地线的顺序。

A09 主板线的 141／143／147／151 mm 外露路径样本无结构干涉，对应所选 152 mm 线材；MIC 选 127 mm，沿用 115–127 mm 外露路径研究。插入量、实际弯曲、保持力和通断仍未实测。旧 A38 模块拆卸和夹线架建议已被当前整体底座及用户“不加线架”的要求取代。

## FFC30: mainboard J13 → voice-a J1

| 出针 | 出端信号 | 入针 | 入端信号 |
|---:|---|---:|---|
| 1 | GND | 1 | GND |
| 2 | ADC_AUDIO | 2 | unconnected-(J1-Pad2) |
| 3 | GND | 3 | GND |
| 4 | I2S_DATA | 4 | I2S_DATA |
| 5 | GND | 5 | GND |
| 6 | I2S_BCLK | 6 | I2S_BCLK |
| 7 | GND | 7 | GND |
| 8 | I2S_WS | 8 | I2S_WS |
| 9 | GND | 9 | GND |
| 10 | I2C3_SCL | 10 | I2C3_SCL |
| 11 | I2C3_SDA | 11 | I2C3_SDA |
| 12 | GND | 12 | GND |
| 13 | IO_INT_N | 13 | IO_INT_N |
| 14 | PRESENT_N | 14 | GND |
| 15 | NRST | 15 | NRST |
| 16 | GND | 16 | GND |
| 17 | HALL1_RAW | 17 | HALL1_RAW |
| 18 | HALL2_RAW | 18 | HALL2_RAW |
| 19 | HALL3_RAW | 19 | HALL3_RAW |
| 20 | GND | 20 | GND |
| 21 | VOICE_EN | 21 | VOICE_EN |
| 22 | REC_LED | 22 | REC_LED |
| 23 | GND | 23 | GND |
| 24 | SPARE_PC13 | 24 | unconnected-(J1-Pad24) |
| 25 | GND | 25 | GND |
| 26 | 3V3_LOGIC | 26 | 3V3_LOGIC |
| 27 | 3V3_LOGIC | 27 | 3V3_LOGIC |
| 28 | GND | 28 | GND |
| 29 | 5V_PROTECTED | 29 | 5V_PROTECTED |
| 30 | 5V_PROTECTED | 30 | 5V_PROTECTED |

## FFC10: voice-a J9 → mic-a J1

| 出针 | 出端信号 | 入针 | 入端信号 |
|---:|---|---:|---|
| 1 | GND | 1 | GND |
| 2 | 3V3_VOICE | 2 | 3V3_VOICE |
| 3 | GND | 3 | GND |
| 4 | I2S_WS | 4 | I2S_WS |
| 5 | GND | 5 | GND |
| 6 | I2S_BCLK | 6 | I2S_BCLK |
| 7 | GND | 7 | GND |
| 8 | I2S_DATA | 8 | I2S_DATA |
| 9 | GND | 9 | GND |
| 10 | GND | 10 | GND |

## PANEL1: voice-a J5 → panel J1

| 出针 | 出端信号 | 入针 | 入端信号 |
|---:|---|---:|---|
| 1 | GND | 1 | GND |
| 2 | KEY1_CONTACT | 2 | KEY_CONTACT |
| 3 | 5V_PROTECTED | 3 | 5V_LED |
| 4 | SLOT1_LED | 4 | LED_A_EN |
| 5 | GND | 5 | LED_B_EN |

## PANEL2: voice-a J6 → panel J1

| 出针 | 出端信号 | 入针 | 入端信号 |
|---:|---|---:|---|
| 1 | GND | 1 | GND |
| 2 | KEY2_CONTACT | 2 | KEY_CONTACT |
| 3 | 5V_PROTECTED | 3 | 5V_LED |
| 4 | SLOT2_LED | 4 | LED_A_EN |
| 5 | GND | 5 | LED_B_EN |

## PANEL3: voice-a J7 → panel J1

| 出针 | 出端信号 | 入针 | 入端信号 |
|---:|---|---:|---|
| 1 | GND | 1 | GND |
| 2 | KEY3_CONTACT | 2 | KEY_CONTACT |
| 3 | 5V_PROTECTED | 3 | 5V_LED |
| 4 | SLOT3_LED | 4 | LED_A_EN |
| 5 | GND | 5 | LED_B_EN |

## PANEL4: voice-a J8 → panel J1

| 出针 | 出端信号 | 入针 | 入端信号 |
|---:|---|---:|---|
| 1 | GND | 1 | GND |
| 2 | KEY4_CONTACT | 2 | KEY_CONTACT |
| 3 | 5V_PROTECTED | 3 | 5V_LED |
| 4 | POWER_LED_EN | 4 | LED_A_EN |
| 5 | REC_LED | 5 | LED_B_EN |

## 装配顺序

先定位并胶接左右底座，再装主板、Voice A 和 MIC-A；保持顶盖取下以操作 FFC 锁扣。四块面板的 J1 在背面，Voice A J5–J8 在正面；两端均按实际针号连接，不按目视左右顺序。三块 Slot 只装 D1，Master 装 D1/D2。面板第 3 针的 5V_LED 对应 Voice A 的 5V_PROTECTED。

四条面板线束需沿静止支撑附近留维护余量，避开齿轮、翻片扫掠区和麦克风声孔；裁线长度未发布。旧两针按钮线束不能代替现有五针面板线束。所有 CSV 结果保持 NOT_TESTED，只有实测后才填写。
