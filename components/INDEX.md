# Component file index

[中文](../docs/zh/component-index.md) · [BOM](../bom/README.md)

<!-- Generated from reference_manifest.json and cad_manifest.json by hw.py docs. -->

Failed attempts remain recorded; only saved files have local links. IC/package references do not establish external-module geometry.

| ID | 文件 / File | 状态 / Status | 来源 / Source | 适用范围 / Applicability |
|---|---|---|---|---|
| DS001 | `components/datasheets/USB4085/USB4085_manufacturer_drawing_TME_mirror.pdf` | download_failed | [GCT via TME](https://www.tme.com/Document/08d809c981f720992117822da2502378/USB4085.pdf) | Manufacturer drawing mirrored by authorized distributor; original GCT endpoint returned 403 |
| DS002 | [components/datasheets/74LVC125A/sn74lvc125a.pdf](../components/datasheets/74LVC125A/sn74lvc125a.pdf) | downloaded | [TI](https://www.ti.com/lit/ds/symlink/sn74lvc125a.pdf) | Alternative 74LVC125A manufacturer; exact MPN remains pending |
| DS003 | `components/datasheets/USB4085/USB4085_drawing.pdf` | download_failed | [GCT](https://gct.co/download?name=USB4085.pdf&type=PDFDrawing) | USB4085 manufacturer mechanical drawing; candidate from CAD assignment |
| DS004 | `components/datasheets/STM32G431RBT6/stm32g431rb.pdf` | download_failed | [ST](https://www.st.com/resource/en/datasheet/stm32g431rb.pdf) | MCU exact family/package datasheet |
| DS005 | `components/datasheets/STM32G431RBT6/AN5093_hardware_development.pdf` | download_failed | [ST](https://www.st.com/resource/en/application_note/an5093-getting-started-with-stm32g4-series--hardware-development-boards-stmicroelectronics.pdf) | MCU hardware design application note |
| DS006 | [components/datasheets/ULN2003A/uln2003a.pdf](../components/datasheets/ULN2003A/uln2003a.pdf) | downloaded | [TI](https://www.ti.com/lit/ds/symlink/uln2003a.pdf) | Driver family datasheet; kit chip manufacturer not verified |
| DS007 | [components/datasheets/MFRC522/MFRC522.pdf](../components/datasheets/MFRC522/MFRC522.pdf) | downloaded | [NXP](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf) | IC datasheet only; not the hiBCTR module mechanical drawing |
| DS008 | [components/datasheets/NTAG215/NTAG213_215_216.pdf](../components/datasheets/NTAG215/NTAG213_215_216.pdf) | downloaded | [NXP](https://www.nxp.com/docs/en/data-sheet/NTAG213_215_216.pdf) | Tag IC datasheet only; not PVC coin assembly dimensions |
| DS009 | `components/datasheets/74LVC125A/74LVC125A.pdf` | download_failed | [Nexperia](https://assets.nexperia.com/documents/data-sheet/74LVC125A.pdf) | Buffer candidate; exact purchased MPN unconfirmed |
| DS010 | [components/datasheets/US5881/us5881.pdf](../components/datasheets/US5881/us5881.pdf) | downloaded | [Melexis](https://www.melexis.com/-/media/files/documents/datasheets/us5881-datasheet-melexis.pdf) | Unconfirmed sensor; incompatible with direct 3.3 V supply |
| DS011 | [components/datasheets/DRV5033/drv5033.pdf](../components/datasheets/DRV5033/drv5033.pdf) | downloaded | [TI](https://www.ti.com/lit/ds/symlink/drv5033.pdf) | Alternative sensor only; not user-confirmed |
| DS012 | [components/datasheets/AP2112/AP2112.pdf](../components/datasheets/AP2112/AP2112.pdf) | downloaded | [Diodes](https://www.diodes.com/datasheet/download/AP2112.pdf) | Unconfirmed LDO candidate |
| DS013 | [components/datasheets/TLV73333/tlv733p.pdf](../components/datasheets/TLV73333/tlv733p.pdf) | downloaded | [TI](https://www.ti.com/lit/ds/symlink/tlv733p.pdf) | Prior CAD assignment LDO; not selected for current aggregate load |
| DS014 | `components/datasheets/STM32G431RBT6/DS12589_stm32g431c6_family.pdf` | download_failed | [ST](https://www.st.com/resource/en/datasheet/stm32g431c6.pdf) | Same DS12589 Rev 6 linked directly by STM32G431RBT6 store page; includes RBT6 |
| DS015 | [components/datasheets/STM32G431RBT6/DS12589_Rev6_manufacturer_mirror.pdf](../components/datasheets/STM32G431RBT6/DS12589_Rev6_manufacturer_mirror.pdf) | downloaded | [ST via datasheets.com](https://www.datasheets.com/stmicroelectronics/stm32g431rbt6/datasheet.pdf) | ST DS12589 Rev 6 (October 2021), 198 pages; includes STM32G431RBT6. Manufacturer PDF mirrored by datasheets.com. |
| DS016 | [components/datasheets/USB4085/USB4085_manufacturer_drawing_Electrokit.pdf](../components/datasheets/USB4085/USB4085_manufacturer_drawing_Electrokit.pdf) | downloaded | [GCT via Electrokit](https://www.electrokit.com/upload/quick/99/9c/b0bc_USB4085.pdf) | GCT drawing Rev A2 (2018-08-15), historical mirror. Current product drawing must be rechecked; not a current production release. |
| DS017 | [components/datasheets/USB4085/USB4085_PCN_20230426.pdf](../components/datasheets/USB4085/USB4085_PCN_20230426.pdf) | downloaded | [GCT](https://gct.co/files/pcns/gct%20usb4085%20b%20pcn%2020230426.pdf) | USB4085-XX-A revision B; PCB footprint unchanged. Older stock rated 3 A collectively on VBUS, newer revision 5 A; host-current permission remains independent. |
| DS018 | [components/datasheets/28BYJ48/ELEGOO_5V_motor_guide.docx](../components/datasheets/28BYJ48/ELEGOO_5V_motor_guide.docx) | downloaded | [ELEGOO official tutorial archive](https://drive.google.com/file/d/1w79tB-q4Uj8ZUvwqBhqp9xp-rt_OPbS9/view?usp=sharing) | 5 V 28BYJ-48 family guide: 50 ohm +/-7% at 25 C; received-lot resistance and unpowered torque unverified. The separate 12 V / 300 ohm PDF in the same archive does not apply. |
| CAD001 | [components/cad/LQFP-64/LQFP-64_10x10mm_P0.5mm.kicad_mod](../components/cad/LQFP-64/LQFP-64_10x10mm_P0.5mm.kicad_mod) | copied_local_library | KiCad 10.0.6 bundled library | Package-level library model; compare with manufacturer dimensions before fabrication |
| CAD002 | [components/cad/LQFP-64/LQFP-64_10x10mm_P0.5mm.step](../components/cad/LQFP-64/LQFP-64_10x10mm_P0.5mm.step) | copied_local_library | KiCad 10.0.6 bundled library | Package-level library model; compare with manufacturer dimensions before fabrication |
| CAD003 | [components/cad/SOIC-16/SOIC-16_3.9x9.9mm_P1.27mm.kicad_mod](../components/cad/SOIC-16/SOIC-16_3.9x9.9mm_P1.27mm.kicad_mod) | copied_local_library | KiCad 10.0.6 bundled library | Package-level library model; compare with manufacturer dimensions before fabrication |
| CAD004 | [components/cad/SOIC-16/SOIC-16_3.9x9.9mm_P1.27mm.step](../components/cad/SOIC-16/SOIC-16_3.9x9.9mm_P1.27mm.step) | copied_local_library | KiCad 10.0.6 bundled library | Package-level library model; compare with manufacturer dimensions before fabrication |
| CAD005 | [components/cad/USB4085/USB_C_Receptacle_GCT_USB4085.kicad_mod](../components/cad/USB4085/USB_C_Receptacle_GCT_USB4085.kicad_mod) | copied_local_library | KiCad 10.0.6 bundled library | Package-level library model; compare with manufacturer dimensions before fabrication |
| CAD006 | [components/cad/USB4085/USB_C_Receptacle_GCT_USB4085.step](../components/cad/USB4085/USB_C_Receptacle_GCT_USB4085.step) | copied_local_library | KiCad 10.0.6 bundled library | Package-level library model; compare with manufacturer dimensions before fabrication |

[Attribution and licenses](NOTICE.md)
