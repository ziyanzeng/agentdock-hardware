# Prototype 2 component evidence

[中文](README.zh-CN.md)

- [Reference manifest](references.json): manufacturer/distributor URLs, download dates, SHA-256 and explicitly retained download failures. Successful replacement records supersede failed retrieval attempts; a failed URL is not a downloaded file.
- [Package review](package-review.json): all 32 new CAD MPNs, pin/package observations and exact procurement pointers. Existing mainboard evidence remains in the parent component manifests.
- [Model dependencies](model-dependencies.json): every native-board model reference resolves on the documented KiCad 10 installation, with hashes. Standard KiCad solids are package illustrations, not vendor-certified fit evidence.
- [Envelope models](models/envelopes/manifest.json): conservative, labelled body/lead-reach reservations generated from package dimensions plus margin. These are not vendor STEP files and omit latch travel, solder joints and cable bend. Their origin is body-centre at PCB surface; do not attach at a pad-1 origin without the documented transform.
- Manufacturer TL2201 Y-actuator STEP remains archived as superseded history; it is no longer fitted. External FB15ANEP4 detector documentation is in [enclosure controls](../../docs/prototype2/enclosure-controls.md); the digital microphone uses its explicit maximum-size envelope. Final button caps, open latches, panel clearances, microphone duct and cable folds must be included during enclosure design.

The exact 2-pin Wurth drawing was verified at the official URL; the family 3-pin drawing is archived and the separate 2-pin dimensions are recorded. Some direct manufacturer cable/PDF downloads were unavailable; the exact manufacturer product/drawing links and verified conductor/contact/thickness facts remain in the sourcing and interface records. Do not relabel those attempts as downloaded. The inherited Lite-On datasheet mirror supplies the LED drawing.

This collection is procurement and CAD evidence. Bench performance, soldering and enclosure acceptance are still pending.
