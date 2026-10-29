# R31 drive, power and interface evidence

[中文](ENGINEERING.zh-CN.md)

The selected white indicator is **ROHM SMLMN2WB1CW1**, a two-terminal 0805 SMD LED, 2.0 × 1.25 × 0.8 mm nominal body, rather than a powered LED module. [DigiKey part page](https://www.digikey.com/en/products/detail/rohm-semiconductor/SMLMN2WB1CW1/9090456), cut-tape ordering number `846-SMLMN2WB1CW1CT-ND`; price remains unknown and stock must be checked at purchase. [ROHM product page](https://www.rohm.com/products/led/chip-leds-mono-color-type/automotive/smlmn2wb1cw-product). The bundled datasheet gives Vf 2.5 / 2.9 / 3.4 V at 5 mA; low-current brightness is not guaranteed by its 5 mA intensity bin.

## Drive and incremental load

Each fitted channel is 5V_PROTECTED → 3.3 kΩ ±1% → LED → AO3400A drain, with source to ground. A 1 kΩ gate resistor and 100 kΩ gate pulldown make it a simple low-side switch. The logic output charges the gate; it does not supply LED current. This avoids relying on a 3.3 V output having enough voltage for a white LED at its upper Vf bound.

The [AO3400A datasheet](https://www.aosmd.com/sites/default/files/res/datasheets/AO3400A.pdf) specifies RDS(on) at VGS = 2.5 V (48 mΩ maximum). TCA9539 specifies VOH ≥2.6 V at VCC =3.0 V and IOH =−8 mA. The actual added DC loading is about 33 µA per enabled panel gate; including the existing 100 kΩ Voice A pulldown gives about 66 µA per output. Even starting from 2.6 V and allowing 1% gate-resistor tolerances, the panel gate is ≥2.574 V. The power channel has R33 plus the panel gate resistor, and remains above 2.5 V with a 3.0 V logic rail. Thus the design uses a specified MOSFET on-resistance condition, not merely its threshold voltage. [AO3400A on DigiKey](https://www.digikey.com/en/products/detail/alpha-omega-semiconductor-inc/AO3400A/1855772).

| Calculation | Result |
|---|---:|
| One LED nominal, (5.0−2.9) V / 3.3 kΩ | 0.636 mA |
| Five LEDs nominal | 3.18 mA |
| Conservative screening: five LEDs, 6 V, Vf =0, resistance −1% | 9.183 mA |
| Additional gate/pulldown allowance | <0.35 mA |
| Conservative incremental supply current | <10 mA |
| Largest LED resistor dissipation in that screening | 11.1 mW |

Six volts is a deliberately conservative screening assumption, not a claim that the input protection is a guaranteed 6 V transient clamp. Vf =0 bounds current without extrapolating the 5 mA Vf minimum into the sub-mA region. All five channels are counted on simultaneously. No credit is taken for removing the four old internal LEDs.

The Prototype 2 engineering allocation reserves **80 mA at 5 V** for the extension. Its A-path estimate is 25 mA controls +40 mA incremental MCU/transport +2 mA audio =67 mA. Adding <10 mA gives **<77 mA**, below that 80 mA planning limit. This preserves a small planning margin; it is not measured headroom. The LEDs draw from protected 5 V, with only the small gate load added to 3.3 V. Existing whole-device motor/NFC and firmware workload limits still apply. In particular, the earlier 1.913 A total-with-reserve estimate did not fit the 1.749 A screening lower bound of the main current limiter; R31 does not resolve that separate whole-device assumption.

Budget source: `docs/prototype2/engineering.md` at source commit `03ce694616a7f1f797079bf53010b97a1a297e06`, sections on extension power and current limiting. A portable excerpt is included in `validation/prototype2-power-budget-excerpt.txt` with the source path/commit. Supplier datasheets are in the native-source archive under `components/prototype2/datasheets/`.

## Controls and assembly implications

Four TL2201EEYA DPDT latching switches use only one pole; their guaranteed contact geometry and 2.50 ±0.38 mm operating travel replace the custom printed lock/cam. The original four Voice A 10 kΩ pullups, 1 kΩ input series resistors, 1 µF capacitors and Schmitt inputs are retained. Firmware must accept a stable level for at least 20 ms; the hardware filter alone is not proof of bounce-free operation.

Three switches are independent selectors, so simultaneous selection remains possible. The fourth is the latching record control. Firmware must not automatically start a recording because that switch is already latched at boot. Freeze target selection during recording and require the existing confirmation flow for changes. Drive the REC LED from actual recording state, not simply the switch level. Initialize LED output latches low before enabling outputs. The hardwired power LED indicates a live logic rail; it does not assert that ASM or the host is ready. No firmware implementation or physical behavioral acceptance is included in this PCB change.

All remote panel connectors use [Würth 61300511121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300511121/4846831), 1×5 at 2.54 mm. Match pins by number. The two FFC interfaces retain their original footprints, rotations, coordinates and electrical meaning. Their actual cable contact-side compatibility, length/bend envelope and continuity are still physical integration checks, not reasons to relocate or repin them in this scope.

## Evidence boundary

The exact saved native hashes, raw CLI and native GUI reports, netlist-to-pad mapping, and Gerber/3D review are included. CLI's 4/9 parity warnings map only to explicitly unconnected pins and remain visible. KiCad 10.0.6 has separate CLI/GUI schematic-loading paths, but no specific upstream bug diagnosis is asserted here. No exclusions were added to obtain a green result.

The next CAD revision uses the saved STEP/native interfaces. The panel is a plain 30 mm square with two 2.7 mm non-plated holes at local (3,15) and (27,15) mm, switch center (15,10) mm, LEDs (9,23)/(21,23) mm, and back header row y=27 mm. Preserve access to the underside harness and load the switch against a flat support; do not transmit repeated button force only through adhesive or the solder joints. Use simple locating features, flat supports and straight posts/beams. No new prototype is released by this package.
