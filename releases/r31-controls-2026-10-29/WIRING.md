# R31 pin-by-pin wiring and actual cable record

[中文](WIRING.zh-CN.md)

Read from the four saved PCB designs: 40 FFC pin pairs and 20 pin pairs across four panel harnesses. Connector positions, orientations and assignments are unchanged. This is not physical continuity or qualification of an ordered cable.

[Machine-readable map and source hashes](wiring-map.json) · [Untested continuity record CSV](wiring-continuity.csv)

## Two FFC links

Main J13–Voice A J1 uses 30 conductors at 0.5 mm pitch; Voice A J9–MIC-A J1 uses 10 at 0.5 mm pitch. Each conductor must preserve the numbered connections below. The owner confirms neither cable is ordered. The selected GCT parts and current route assumptions are in [FFC selection](FFC_SELECTION.md).

Earlier work proposed opposite-face contact candidates and identified a reversal risk for same-face cables in these interfaces. Establish conductor identity with the cable disconnected, then verify insertion against connector pin numbers; the folded shape does not prove identity. Multiple ground contacts are already connected on the boards, so testing a seated cable cannot independently establish every ground conductor position.

A09 main-route samples at 141/143/147/151 mm external length clear the assembly for the selected 152 mm cable. MIC retains the 115–127 mm external study for the selected 127 mm cable. Engagement, bend behavior, retention and electrical continuity remain unmeasured. Old A38 module-removal and cable-holder suggestions are superseded by the current integral base and the owner’s no-holder instruction.

## FFC30: mainboard J13 → voice-a J1

| From pin | From net | To pin | To net |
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

| From pin | From net | To pin | To net |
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

| From pin | From net | To pin | To net |
|---:|---|---:|---|
| 1 | GND | 1 | GND |
| 2 | KEY1_CONTACT | 2 | KEY_CONTACT |
| 3 | 5V_PROTECTED | 3 | 5V_LED |
| 4 | SLOT1_LED | 4 | LED_A_EN |
| 5 | GND | 5 | LED_B_EN |

## PANEL2: voice-a J6 → panel J1

| From pin | From net | To pin | To net |
|---:|---|---:|---|
| 1 | GND | 1 | GND |
| 2 | KEY2_CONTACT | 2 | KEY_CONTACT |
| 3 | 5V_PROTECTED | 3 | 5V_LED |
| 4 | SLOT2_LED | 4 | LED_A_EN |
| 5 | GND | 5 | LED_B_EN |

## PANEL3: voice-a J7 → panel J1

| From pin | From net | To pin | To net |
|---:|---|---:|---|
| 1 | GND | 1 | GND |
| 2 | KEY3_CONTACT | 2 | KEY_CONTACT |
| 3 | 5V_PROTECTED | 3 | 5V_LED |
| 4 | SLOT3_LED | 4 | LED_A_EN |
| 5 | GND | 5 | LED_B_EN |

## PANEL4: voice-a J8 → panel J1

| From pin | From net | To pin | To net |
|---:|---|---:|---|
| 1 | GND | 1 | GND |
| 2 | KEY4_CONTACT | 2 | KEY_CONTACT |
| 3 | 5V_PROTECTED | 3 | 5V_LED |
| 4 | POWER_LED_EN | 4 | LED_A_EN |
| 5 | REC_LED | 5 | LED_B_EN |

## Assembly sequence

Locate and bond the two base halves, then mount mainboard, Voice A and MIC-A. Keep covers removed for the FFC actuators. Panel J1 is on the back; Voice A J5–J8 are on the front. Wire by actual pin number, not apparent left-to-right order. Three Slot boards fit D1 only; Master fits D1/D2. Panel pin 3, 5V_LED, connects to Voice A 5V_PROTECTED.

Route the four panel harnesses beside stationary supports with service slack, away from gears, leaf sweeps and the microphone opening; cut lengths are not released. Old two-wire button leads cannot replace the new five-wire panel harnesses. CSV results remain NOT_TESTED until measured.
