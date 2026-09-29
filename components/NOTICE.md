# Reference attribution

Manufacturer/distributor PDFs and the original specification are preserved as source material. Their ownership remains with their authors. `reference_manifest.json` retains source URLs, retrieval outcomes and file hashes; a failed download is not a saved file.

KiCad package footprints and STEP models were copied from the installed KiCad 10.0.6 library. Attribution: KiCad Library Contributors. See [official library license](https://www.kicad.org/libraries/license/) and the retained [KiCad license](licenses/KiCad-LICENSE.md).

J2 uses the unmodified standard `Connector_USB:USB_C_Receptacle_GCT_USB4085` footprint also used by CAD-assignment. The former custom AgentDock library and its registration were removed on 2026-09-28 at the user's request. USB4085-GF-A is selected; received-part inspection remains pending. Standard body-outline silk crosses the board edge and produces two recorded DRC warnings; the user explicitly approved these two silk-only findings on 2026-09-28. They are individually excluded with comments; the global silk rule remains enabled.

The project-local `pcb/AgentDock.kicad_sym` contains a DRV5023AJELPGMQ1 symbol adapted from KiCad’s DRV5033 drawing, with LPG pin names/types and part data checked against TI. Attribution: KiCad Library Contributors, under the retained KiCad library license. This library contains no USB footprint.
