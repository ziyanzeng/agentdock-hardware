# TA review — USB data, CC and NFC reset

> Historical report/export snapshot. The 2026-09-29 [USB correction and new schematic annotations](../usb-layout-improvement/README.md) supersede its USB routing status and contain the current ERC/DRC/hash evidence. [Current readability PDF](../usb-layout-improvement/agentslot_g431_readability_improvement.pdf). Electrical connections in the two schematics are unchanged by that annotation update.

[Option B](../../README.md) · [中文](README.zh-CN.md) · [Measured evidence](audit.json)

Reviewed 2026-09-29 against the native **Option B LDO** schematic and PCB, plus the independent readability schematic. The seven relevant signal nets match between both schematics. Computer use confirmed the visible connector and reset groups. This audit changes documentation only; the native designs remain unchanged. Input hashes, net membership and measured trace paths are in `audit.json`.

| Concern | Finding | Disposition |
| --- | --- | --- |
| USB D+/D− length | Correct schematic polarity; PCB pair has unequal lengths, different layer paths and asymmetric ESD branches | Rework USB routing before closing this review |
| CC1/CC2 appear floating | Both connect to the MCU's UCPD CC and corresponding dead-battery pins | Retain topology; explain internal Rd and verify firmware handover |
| NFC reset held low | R24–R26 are weak 100 kΩ pull-downs; each net also connects to an MCU output | Drive high for operation; verify module's own reset bias before claiming a guaranteed default-low state |

## 1. USB data: schematic connectivity versus PCB geometry

J2 A6/B6 share `USB_D_P` and U1.46/PA12. J2 A7/B7 share `USB_D_N` and U1.45/PA11. A6 and B6 are duplicate contacts of the same polarity; A7 and B7 are the other polarity. D+ and D− form the differential pair. The length of a line on the schematic has no physical timing meaning.

G431's USB interface is Full-Speed, **12 Mbit/s**; the computer's Thunderbolt capability does not change that device rate. [ST DS12589, §3.34](https://www.st.com/resource/en/datasheet/stm32g431k6.pdf)

| Native PCB measurement | D+ | D− |
| --- | ---: | ---: |
| J2 A contact → MCU, planar trace centerline | 19.816 mm | 28.461 mm |
| Corresponding B contact → MCU | 21.518 mm | 30.163 mm |
| Same-polarity A↔B bridge at J2 | 1.702 mm | 1.702 mm |
| Branch to ESD device U9, trace to pad contact | 3.273 mm | 5.803 mm |

The main-path mismatch is **8.645 mm**. These figures exclude via barrels and connector/package internals. They are not the sum of every segment on each branched net. D+ primarily uses `Power_Signals` then F.Cu; D− takes a separate B.Cu → `Power_Signals` → F.Cu path. This is not a consistently adjacent pair. Two vias exist on each whole net, but one D+ via serves only its ESD branch; whole-net via counts conceal the asymmetry.

**Recommended correction:** route the pair together with a consistent reference plane, symmetric transitions and short connector-side ESD connections. Seek near-equal lengths by simplifying the route first, rather than adding an 8.65 mm serpentine to the current D+ route. TI's general guidance supports parallel symmetric routing, balanced transitions and connector-side ESD placement; its device-specific numerical limits are not STM32G431 requirements. [TI SPRAAR7J, §§3.3, 3.9, 3.13–3.14](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf)

A nominal 90 Ω differential design target must be evaluated using the manufacturer's actual stack-up and trace spacing. The existing 0.25 mm width alone proves no impedance value. The length difference alone does not prove failure at 12 Mbit/s; neither a clean connectivity DRC nor a short total route proves signal integrity. This routing issue remains open.

## 2. USB-C CC: internal sink termination, not floating

| Receptacle | Verified MCU connections | Other connection |
| --- | --- | --- |
| J2 A5 / CC1 | PB6 / UCPD1_CC1, pin 59; PA9 / DBCC1, pin 43 | U10.3 ESD |
| J2 B5 / CC2 | PB4 / UCPD1_CC2, pin 57; PA10 / DBCC2, pin 44 | U10.5 ESD |

This is the ST VBUS-powered sink/dead-battery topology: matching DBCC and CC nets make internal Rd available before MCU power-up. The G431 provides nominal 5.1 kΩ Rd internally. [ST AN5225, §11.3.2.1 and Figure 21](https://www.st.com/resource/en/application_note/an5225-introduction-to-usb-typec-power-delivery-for-stm32-mcus-and-mpus-stmicroelectronics.pdf), [DS12589, pin-table note 6, p.60](https://www.st.com/resource/en/datasheet/stm32g431k6.pdf)

**Keep these connections.** CC1 and CC2 must remain separate. Do not add sink-side Rp, or blindly parallel external 5.1 kΩ resistors with active internal 5.1 kΩ Rd: that would be approximately 2.55 kΩ. Add a schematic note identifying internal Rd and the reserved CC/DBCC pins in a subsequent design revision.

Firmware must preserve sink termination through initialization. In particular, review startup code that sets `PWR_CR3.UCPD1_DBDIS`; do not disable dead-battery termination before normal sink termination is established. Do not repurpose these pins as ordinary GPIO/UART. Verify cold attach, both C-to-C plug orientations, MCU reset and replug. Correct Rd detection alone is not evidence that the Mac grants the full intended load current.

## 3. NFC reset: default bias versus active drive

| Header reset | MCU | Weak bias |
| --- | --- | --- |
| J6.7 / NFC1_RST_N | PB10, U1.30 | R24, 100 kΩ to GND |
| J7.7 / NFC2_RST_N | PB11, U1.33 | R25, 100 kΩ to GND |
| J8.7 / NFC3_RST_N | PB12, U1.34 | R26, 100 kΩ to GND |

Here “pin 7” means the mainboard header; the MFRC522 IC calls its reset input **NRSTPD, pin 6**. NRSTPD low holds the IC in power-down; operation requires high, and a rising edge releases reset. [NXP MFRC522, Table 3 and §§8.6.1/8.8](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf)

The schematic does **not** directly short reset to ground. A push-pull MCU output can drive it high despite 100 kΩ: the pull-down draws only 3.3 V / 100 kΩ = **33 µA** per channel. MCU firmware must actively drive high after module power is stable; leaving the pin low, high-impedance, or relying only on an open-drain release without a verified pull-up is insufficient.

**Unresolved hardware assumption:** we have not verified the reset resistor network on the purchased HiLetgo modules. A hypothetical 10 kΩ module pull-up against our 100 kΩ pull-down produces 3.3 × 100 / 110 = **3.0 V**, so the claimed passive “default reset” would not hold. That example is a calculation, not a measurement of the purchased board. An external pull-down is therefore not inherently wrong, but its default-state guarantee is currently unsupported.

Recommended disposition: retain independent MCU reset control; inspect/measure the received module's reset bias before selecting final bias values or DNP status. Keep the shared NFC power switch off until firmware is ready; drive resets low before enabling module power, then raise each reset and verify SPI identification and tag reads. This is a proposed sequence, not implemented firmware or a completed bench test. Follow the existing switched-rail anti-backfeed requirements.

## Review closure checklist

- [ ] Rework USB pair/ESD routing; remeasure both connector orientations and inspect reference-plane continuity.
- [ ] Bind USB width/gap to the chosen board stack-up; rerun DRC after routing changes.
- [ ] Annotate internal CC Rd and NFC reset drive/default behavior in both LDO schematic views.
- [ ] Review UCPD startup and test cold attach, reset and both cable orientations.
- [ ] Check each received NFC module's RST bias; verify low during commanded reset and high during operation.
- [ ] Verify all three NFC modules initialize/read independently and across shared power cycles.

No ERC/DRC was rerun for this documentation-only audit. No USB compliance, firmware, module measurement or fabrication approval is claimed.
