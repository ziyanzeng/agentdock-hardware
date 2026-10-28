# H01 / A38 — harness interfaces and FFC access

[中文](HARNESS_INTERFACES.zh-CN.md) · [Current design](README.md)

Current supersession (2026-10-28): H02/A39 selects a developed 115–127 mm external MIC route with 0150200104 (127±4 mm total) as the new unqualified cable candidate. See [route evidence and limits](MIC_FFC_ROUTING.md). H01/A38 findings below remain historical; the old 76 mm candidate is not the selected route. A40 retires all exposed lights and optical hardware; [indicator decision](INDICATOR_DECISION.md).

A38 is a separately renamed A37 copy. It changes one S2 left support in place, retains all 2,750 other visible body summaries, and removes the disproved hidden A15 ribbon reserve. All 2,751 current visible bodies remain; no historical assembly is embedded. It is a review candidate, not a manufacturing or electrical release.

## Physical interface correction

The A37 Voice A J1 straight cable reserve intersects the S2 front support column by 1.05 mm³. The finger approach reserve also intersects that support. A38 shifts the column outward to X153.5–158.5 mm and opens the inner relief all the way to its foot. A small closed notch was deliberately avoided: it would trap a connected cable when lifting the selector module.

The column remains 5×3 mm (15 mm²). Its front foot contact reduces from 32 to 20 mm²; three other module feet remain unchanged. The nominal clearance to the 16 mm wide cable envelope is 0.5 mm. No part or fastener is added. This preserves nominal section area, not demonstrated strength, rocking resistance or dimensional tolerance. The changed support is one closed, connected STL shell.

136 sampled S2 module positions clear remaining native solids and the straight J1 cable reserve: lift 80 mm, then move forward 110 mm. Remove the front cover first; disconnect S2 selector/REC leads before moving the module. Keep the main/Voice FFC seated until the module is clear, then operate J1. This result covers the first 8 mm of the FFC, not a complete routed cable or a continuous collision sweep. The first test accidentally left the A29 front-right cover in its fixed set; that failed result and independent native are preserved. Correcting the service set produced the passing result without changing geometry.

| Connector | Nominal straight-tail reserve | Actuation access / dependency |
|---|---|---|
| Main J13 | 8 mm, 16 mm wide, 0.35 mm thick; A37 clear | Stated rectangular finger reserve clear with covers removed |
| Voice J1 | Same reserve; A37 blocked, A38 clear | Remove S2 module before actuation; no narrow screwdriver access assumed |
| Voice J9 | 8 mm, 6 mm wide, 0.35 mm thick; clear | Stated finger reserve clear with covers removed |
| MIC J1 | Same 10-way reserve; clear | Keeper blocks finger reserve; remove keeper/pads and support PCB before unlocking |

Entry points use the outer bounds of the exact connector STEP. They are **not measured socket insertion depths**. Finger boxes are nominal design reservations, not measured fingers or a modeled actuator sweep. MIC remains attached to the base front wall and ordinary cover removal requires no MIC disconnection.

## Pin identity and cable candidates

Read-only KiCad extraction covers 19 connectors on the three active boards. All three PCB hashes still match the R07 baseline; `pcb-connectors.json` includes every named USB pad as well as numeric header contacts. `ffc-pin-map.json` checks all 40 cable pairs against the current `interface.json`. Main/Voice pins 2 and 24 are unused at Voice; pin 14 grounds the presence input intentionally. No PCB, BOM or net meaning was changed.

| Link | Baseline cable | Candidate for further qualification | Status |
|---|---|---|---|
| Main J13 → Voice J1 | 0150200323, same-face | Molex **0150200324**, opposite-face, gold, 30 ways, 127±4 mm | Intended 1:1 mapping inferred; route and physical continuity open |
| Voice J9 → MIC J1 | 0150200095, same-face, 30 mm | Molex **0150200100**, opposite-face, gold, 10 ways, 76±3 mm | Contact candidate only; length not accepted |

Both ends use identical bottom-contact FH12 connectors with the same pin ordering relative to their entry face. Opposed entries with a same-face cable reverse the numbered row; folding does not alter conductor identity. This predicts main GND1 → supply30 and MIC supply2 → GND9. Opposite-face termination is the candidate correction. This is geometric reasoning, **not a substitute for unpowered end-to-end continuity and short checks before energizing**.

Hirose specifies 0.3±0.05 mm gold-plated mating ends. Molex's 15020 drawing gives 4±0.8 mm exposed contacts and 6±2 mm stiffeners. Therefore the mechanical probe reserves 8 mm straight from the outer mouth without subtracting an unverified insertion depth. A15's tin-plated 15266 candidates are superseded by the gold 15020 contact candidates above. Manufacturer bend radius, exact engagement and allowable static twist are still unconfirmed. The Hirose operating instructions require full parallel insertion and prohibit releasing the actuator with a thin screwdriver; service space must support the intended manual operation.

Primary references: [Hirose FH12-10S](https://www.hirose.com/en/product/p/CL0586-0522-3-55), [Hirose series catalog](https://www.hirose.com/en/product/series/FH12/documents?path=/api/v1/series/FH12/documents/product_series_catalog/content?lang%3DEN), [Molex SD-15020-001 revision F](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/150/15020/150200175_sd.pdf). Retrieval details and limitations are in `evidence/H01/sources.json`.

[DigiKey 0150200100](https://www.digikey.com/en/products/detail/molex/0150200100/2817208) and [0150200324](https://www.digikey.com/en/products/detail/molex/0150200324/2972433) are catalog candidates. Returned indexed pages showed stock, but their crawl ages were three weeks and seven months respectively. **Current stock and delivery date are not verified; no order was placed.**

## Rejected microphone ribbon assumption

The former S curve has a 51.43 mm centerline, but combines edgewise bending with width rotation. Re-evaluating the prescribed surface at 640 and 1,280 intervals gives local edge/center length ratios of approximately 0.835–1.173 for a 5.5 mm test strip. The edges cannot remain the same length as the original flat strip under that prescribed deformation. This is a metric test, not a finite-element strain result; another route may still work.

Consequently the old “13.57 mm minimum spare length” arithmetic does **not** establish 76 mm cable reach. A38 removes the 64-body reserve instead of leaving it available for false confidence. The 76 mm option remains only a contact/length candidate. Route redesign must include straight stiffeners, real bend/fold/twist constraints, separate engagement allowances, end orientation, slack and strain relief. If that route needs more length, choose and verify another exact cable before fixing clamp positions. The short 30 mm baseline remains unsuitable for the current board separation.

## Complete harness register and next design work

`evidence/H01/harness-register.json` covers all 20 links and every PCB connector: two FFCs; three each of NFC, driver logic/power, original motor leads, Hall and selector; REC J8; external USB; temporary SWD. It adds the previously missing REC harness. Source PCB fields retain several mainboard header MPNs as TBC; archived suggested header parts are not silently promoted to verified mating assemblies.

1. Resolve both real FFC shapes and form a service loop without pulling the FH12 actuators. Check the complete S2 extraction against those shapes and recheck front cover and selector service. A40 has no optical service task.
2. Select actual female housings/contacts/wire for the headers; map RC522 by printed signal labels and split the driver six-wire input correctly. Do not assume kit pin order.
3. Place removable, open-sided strain relief on the base or removable modules, away from gears/flaps, sound inlet and NFC antenna keepouts. No wire may depend on a removable cover for retention.
4. Establish cut lengths from routed paths, terminal engagement and service slack. Record every unplug location in the module sequence; never pull a module free by its wires.
5. Print/measure the changed support and qualify its smaller front foot, then test connected-cable service, real connector actuation and continuity. Full wiring, acoustic, RF, thermal and mechanical acceptance remain open.

Evidence: `evidence/H01/{pcb-connectors,ffc-pin-map,ffc-access,corridor-metric,harness-register}.json`; `evidence/A38/{geometry-check,selector-service,mesh-qa,reopen,export}.json`. A38 native/exports and the historical rejected attempt are saved independently. S01/P02 packages and P03 shell study remain unchanged; the A38 support STL is an engineering export, not a new sliced handoff.

Storage verification: A38 and the separate rejected attempt completed private Fusion upload/processing, bringing the index to 117 natives. Reopened A38 cloud v1 matches all 2,751 local visible summaries. No working documents remain open; Git synchronization is checked after the scoped commit.

## H03 continuation — orientation study, 2026-10-28

With the optical subsystem removed, the square 52×52 mm Voice mounting pattern allows quarter-turn placement without moving its four bosses. A read-only Fusion probe rotates the complete PCB/electronics payload: **51 top-level components, 679 B-Rep bodies**. The fixed mounting screws, nuts and other assembly bodies remain in place. The A39 MIC routing mesh is explicitly excluded because moving J9 would invalidate it; this study does not claim a connected assembly.

| Voice angle about X167/Y41 | Static PCB/electronics collisions | J1 tail / finger reserve | J9 tail / finger reserve |
|---|---:|---|---|
| 0°, current | 0 | Tail clear; finger hits S2 left support, 110.700 mm³ | Both clear |
| −90°, clockwise in XY | 0 | Both clear | Tail clear; finger hits S2 left support, 2.700 mm³ |
| +90° | 0 | Tail clear; finger hits S2 guide, 3.762 mm³ | Both clear |
| 180° | 0 | Tail hits S2 left support, 1.575 mm³; finger hit 287.550 mm³ | Both clear |

Finger reservations are the same nominal boxes as H01 with covers removed. Their intersections are dependency warnings, not measurements of fingers or actuator motion. The current J1 dependency remains removal of S2 before actuation. Quarter turns are alternative installation orientations, not a proposed rotation of a populated board inside the product.

The clockwise hypothesis places J1 at (137.6,41,14.7), facing main J13 at (107.4,40,12.7), but J9 moves to (164,11.6,14.7). The 30-way cable still must satisfy its contact-side and conductor-order constraints. A finite search of one to four cylindrical bends, radius ≥4 mm, 16 mm width reserve and 8 mm straight ends found **no candidate up to 131 mm** for either current or clockwise placement in the stated bounds. Current placement has sampled-family solutions at 168.758 mm and above; clockwise placement has none below the search cap of 180 mm. This is not a proof that a real 127 mm cable cannot fit: the operation family and basic feasible solutions are restricted, and unmodeled routes remain possible. Neither cable length nor electrical BOM is changed from this search.

**Decision:** do not promote a rotated assembly or another cable merely from static board clearance. Retain A40 and its existing MIC reference until both complete routes, contact mapping and accessible retention are established together. No A41 native was created; A40's SHA-256 is unchanged. The probe ended with zero open Fusion documents. Evidence: [native orientation results](evidence/H03/voice-orientations.json), [payload index](evidence/H03/voice-payload-index.json), [finite search and limits](evidence/H03/search.json), and the executed source snapshots alongside them.
