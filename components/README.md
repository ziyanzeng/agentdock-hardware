# Component reference library

[中文](../docs/zh/components.md) · [File index](INDEX.md) · [BOM](../bom/README.md) · [Attribution](NOTICE.md)

`datasheets/` contains manufacturer PDFs and identified distributor mirrors. `cad/` contains package-level footprint/STEP references copied from KiCad 10.0.6; J2 uses the installed standard `Connector_USB:USB_C_Receptacle_GCT_USB4085` from CAD-assignment. Neither category establishes the dimensions of a purchased breakout module.

The JSON manifests record repository-relative file paths, stable reference IDs, source, scope, retrieval state and SHA-256. Failed download attempts remain recorded even when an alternative mirror succeeded. BOM rows refer to these IDs. Preserve successful records when adding a new source; do not overwrite a manifest with a partial download batch.

The original specification and nonmatching TS-24BYJ48A drawing are in [historical references](../docs/references/README.md). A candidate datasheet is not an approved component. Use the selection and notes columns of the current BOM.
