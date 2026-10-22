# MCU and connector pin review

[中文说明](#中文说明) · [64-pad intent](../../pcb/prototype2/mainboard/mcu-pin-intent.json) · [Manufacturer source manifest](../../components/prototype2/references.json)

STM32G431RBT6 means LQFP64, 128 KB flash, not the pin numbering of LQFP48 or LQFP100. Review against ST DS12589 Rev 6 pin/alternate-function tables. The executable independent audit compares the physical U1 pads to all 64 intended nets and verifies both cable interfaces separately from schematic parity.

| Function | Port / LQFP64 pad | Mode / constraint |
|---|---|---|
| I2S2 WS | PF0 / 5 | AF5; HSE input unavailable |
| I2S2 BCLK | PF1 / 6 | AF5; HSE output unavailable |
| I2S2 DATA | PB15 / 37 | AF5; MCU receive; old NFC3 IRQ moved |
| NFC3 IRQ | PC15 / 4 | GPIO EXTI15; no LSE oscillator |
| ADC audio | PA4 / 18 | ADC2_IN17, analog, no pullup |
| I2C3 SCL | PA8 / 42 | AF2, open drain; main R56 pullup |
| I2C3 SDA | PC11 / 53 | AF8, open drain; main R57 pullup; old M3_IN4 moved |
| M3_IN4 | PD2 / 55 | GPIO; inherited active-level/bias retained |
| Expander IRQ | PB3 / 56 | EXTI3; disable JTDO/TRACESWO ownership, retain SWD |
| Audio enable | PC12 / 54 | GPIO; main pulldown; drives independent audio LDO EN |
| Daughter presence | PC14 / 3 | GPIO polling; grounded on daughter; no LSE |
| Recording lamp | PA3 / 17 | GPIO only, no EXTI3 allocation |
| Hall 1 / 2 / 3 | PA0 / 12, PA1 / 13, PA2 / 14 | GPIO EXTI0/1/2; main series resistors, optional filter caps |
| Spare | PC13 / 2 | GPIO reserved; do not claim EXTI13 while NFC2 uses it |
| SWDIO / SWCLK | PA13 / 49, PA14 / 50 | Retained debugging; PA14 EXTI not used |
| NFC1 / NFC2 IRQ | PB12 / 35, PB13 / 36 | EXTI12 / EXTI13 |
| Reset | PG10-NRST / 7 | Preserve reset option-byte function, never repurpose as GPIO |

The interrupt ownership set is Hall 0/1/2, expander 3, NFC 12/13/15. Presence is polled and the spare is not assigned an interrupt. PC13/14/15 have backup-domain pad limitations; they are used as low-rate input/unused reserve here, not high-current outputs. PF0/1 clock use requires no external HSE. System, I2S and USB clock feasibility is in [engineering.md](engineering.md), with firmware validation still pending.

## Connector review

Main J13 follows the full [30-pin table](../../pcb/prototype2/interface.json). Daughter J1 pin 14 is hard GND (presence), pin 24 unconnected reserve. A leaves pin 2 unconnected; C leaves pins 4/6/8 unconnected. Power pairs 26/27 and 29/30 are both connected; no switched motor rail is on either connector. A J9 and carrier J1 follow the 10-pin table; carrier DATA uses its local 33 ohm series resistor. Carrier microphone LR and CONFIG are grounded.

Main BCLK/WS damping is on the source side. C ADC output passes daughter R41=100 ohm and main R51=1 kohm, with main C40=1 nF to GND. The audio LDO output is VOICE_3V3 and never joins LOGIC_3V3. The mechanical connector drawings, actual footprint pad pitch and the unpowered cable pin-to-pin test are separate checks; electrical net parity alone cannot prove cable orientation.

## 中文说明

这份表按 **LQFP64 的物理焊盘号**核对，不能套用 48/100 脚封装。新增 I²S 使用 PF0/PF1/PB15；NFC3 IRQ 移到 PC15，M3_IN4 移到 PD2；I²C3 用 PA8 AF2 和 PC11 AF8，ADC 用 PA4/ADC2_IN17。PB3 只给扩展器中断，保留 SWD 并取消 JTAG/SWO 对 PB3 的占用。Hall 使用 EXTI0/1/2，扩展器 EXTI3，NFC EXTI12/13/15；PC14 在位轮询，PC13 备用不申请 EXTI13。PF0/1 不再支持 HSE，PC14/15 不装 LSE。独立脚号/接口检查与原理图-PCB 一致性都必须通过，时钟及中断固件尚未实现。
