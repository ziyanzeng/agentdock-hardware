# P05 NFC + button on one plate

[中文](README.zh-CN.md) · [Assembly](ASSEMBLY.md) · [Test record](TEST_RECORD.md)

This owner-requested arrangement combines NFC and B4_X into **one plate with 25 instances**. Only XY positions change; geometry, quantities, orientations and process settings are retained. Historical two-plate outputs remain unchanged. Use this directory's one-plate files for this request.

- Editable project: [projects/P05_NFC_BUTTON_X1C_PLA_04.3mf](projects/P05_NFC_BUTTON_X1C_PLA_04.3mf)
- Sliced plate: [print/P05_NFC_BUTTON_X1C_PLA_04.gcode.3mf](print/P05_NFC_BUTTON_X1C_PLA_04.gcode.3mf)
- Plain G-code alternative: [print/P05_NFC_BUTTON_X1C_PLA_04.gcode](print/P05_NFC_BUTTON_X1C_PLA_04.gcode)

**Print once, not once per file format.** Open the editable file as a project in Bambu Studio, retaining its settings. Confirm X1 Carbon / 0.4 mm / PLA / Textured PEI Plate. Re-slice if the actual material or bed differs. Keep 100% scale, orientation, automatic supports and **by-layer** sequence, not by-object printing. If the setup matches, copy the sliced `.gcode.3mf` to microSD and select it on the printer. Do not unzip the `.gcode.3mf`.

Estimate: **6 h 54 min 43 s, 74.50 g**, versus 7 h 03 min 54 s / 74.82 g previously: 9 min 11 s and 0.32 g saved. The main benefit is one loading/start/removal cycle. Cleanup/assembly time is additional. One available color suffices; no filament changes required.

![Combined layout](images/COMBINED-plate_1.png)

Contents: four NFC parts, 19 button/support parts and two alternative 1.0/1.4 mm springs. The button set includes the nominal 1.2 mm spring; fit only one spring at a time. Electrical testing still requires the real NKK FB15ANEP4 with its M5 nut, four M2.5×20 screws, two insulated wires and a multimeter. These are not printed. No additional metal return spring is needed.

Part envelopes retain 8 mm spacing and the original 3 mm brim settings. Actual extrusions including support/brim occupy X20.722–228.878, Y28.794–215.108 mm and maximum Z53 mm, within the bed and clear of the excluded region. Counts, checksums, profiles, warning-free slicing and plate inspection pass. Physical fit, automatic routing and support cleanup remain untested.

This only adds combined slicing files; Fusion models, older slices and the parent thread's registries remain unchanged. See [toolpath checks](evidence/toolpath-qa.json) and [layout provenance](evidence/layout.json).
