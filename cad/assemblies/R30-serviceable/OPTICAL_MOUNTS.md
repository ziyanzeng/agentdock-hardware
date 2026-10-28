# Five indicator paths — A29 review candidate

[完整中文版](OPTICAL_MOUNTS.zh-CN.md) · [Native](native/AgentDock_R30_A29_LightGuides.f3d) · [Evidence](evidence/A29/) · [Native view](images/R30_A29_optics.png)

**Retired by the owner on 2026-10-28. A40 removes this complete optical subsystem and closes its holes. Board LEDs remain for internal debug, with zero external status LEDs. This page is historical evidence; do not procure or build its rods, receivers or windows. [Current decision](INDICATOR_DECISION.md).**

A29 replaces the five floating panel stubs with five straight clear-rod paths, three printed PCB-supported receivers and five short cover windows. The long rods stay with the base; only the short windows move with the front cover. The air gaps permit independent cover removal. The front-wall microphone, its keeper/seal and its proposed FFC space are retained. This is a nominal mechanical candidate, not an optical or print release.

## Electrical identity and layout

The current Voice A source and versioned BOM assign LTST-C170KGKT to all seven fitted LEDs. The existing source signal mapping is retained; no PCB/net/BOM changes were made. Exact input hashes and source paths are in [reference-inputs.json](evidence/A29/reference-inputs.json). Imported LED bodies are generic KiCad package references, not exact supplier CAD.

| PCB reference | Visible function | LED world XY, mm | Cover window XY, mm |
|---|---|---|---|
| D1 | SLOT1 | 151, 69 | 151, 69 |
| D2 | SLOT2 | 166, 69 | 166, 69 |
| D3 | SLOT3 | 181, 69 | 181, 69 |
| D4 | REC | 186, 59 | 196, 69 |
| D7 | VALID | 152, 28 | 140, 69 |

D5 QUAL, D6 HEARTBEAT and the mainboard diagnostic/power LEDs have no external windows. The previous five holes at Y15 are filled. The new row at Y69 is behind the central selector; left-to-right order is VALID, SLOT1, SLOT2, SLOT3, REC. Labels and visibility from the user's seated position remain a human-factors review item. Yellow CAD coloring distinguishes optical stock; it does not specify yellow material or emitted color.

## Optical interfaces and retention

Candidate stock is [U.S. Plastic 44651 / 5502](https://www.usplastic.com/catalog/item.aspx?itemid=37949), nominal 1/8 inch clear extruded acrylic with ±0.010 inch supplier diameter tolerance: 3.175±0.254 mm. This is a dimensional/material candidate; optical performance is not characterized for this assembly and nothing has been purchased. Do not substitute printed opaque blue/orange rods.

Each rod starts at LED XY / Z16. Its axis points toward the corresponding cover window at Z68.8; its end center stops at Z66.5. Three slot paths are vertical; REC and VALID are inclined. Individual nominal cut lengths and axes are in [design.json](evidence/A29/design.json); lengths exclude a final cutting/finishing allowance, which must be set after the optical trial. Rod ends need square cuts relative to their axes and an appropriate polished finish. No ray trace or brightness prediction is claimed.

Receivers have short Ø3.8 mm open bores, Ø2.8 annular bottom stops and Ø4.4 upper adhesive recesses. The lower bodies are trimmed above Z15.1 to clear the generic LED tops and nearby resistors. Proposed rod retention is an opaque electronics-compatible neutral-cure adhesive in the upper recess only. Exact product, PMMA/printed-polymer compatibility, curing, pull-out strength and side-light isolation remain unselected/unvalidated. Adhesive must not fill the LED input or touch components. The blue/orange print's opacity must be measured.

Five nominal Ø3.175×3.2 mm clear window pieces sit in the cover's Ø3.8 recesses on annular seats at Z68.8; the through aperture is Ø2.8. Perimeter adhesive is proposed for window retention. The lower rods do not enter these seats, so lifting/sliding the cover does not bend or unplug a rod. Gap, angular mismatch, brightness, crosstalk and off-state leakage require a powered prototype. Long rods without full opaque sleeves remain an explicit optical risk.

## PCB fixation and assembly

Three receivers share three of Voice A's original four mounting holes. The rear-left receiver carries SLOT1; the rear-right receiver carries SLOT2/SLOT3/REC; the front-left receiver carries VALID. Short board-edge locators restrain rotation. There is no crossbar across the central button support.

The base now represents actual retention at all four Voice A holes: two M2.5×12 rear screws, one M2.5×16 front-left screw and one M2.5×10 front-right screw, with four nominal AF5×2 mm nuts. The open nut channels are 5.4×2.4 mm and can be accessed before board installation. The fastener bodies are dimension-derived references, not purchased-lot CAD. [Socket-head dimensions](https://www.westfieldfasteners.co.uk/Datasheets/ScrewBolt_SHCap_M.pdf) and [nut dimensions](https://www.westfieldfasteners.co.uk/Datasheets/Nut_Hex_M.pdf) support the nominal envelope; selected length/material/thread engagement and actual hardware require verification. Threads are not modeled.

Install nuts from the open ends, place the board on its bosses, fit receivers and board screws, then install finished rods and cure their retained joints off power. Install windows separately in the cover. The imported substrate is 1.51 mm thick versus the specified nominal 1.6 mm, so actual receiver seating/preload must be measured. Do not clamp across components or infer a safe torque from CAD. Whole-board service with all harnesses is not qualified by these checks.

For optical service, remove the front cover; retain the rear cover, flip, reader and button modules. Service VALID first, SLOT1 second, and the SLOT2/SLOT3/REC receiver third. Loosen each receiver screw upward 5 mm, lift the complete receiver/rods/screw 8 mm, offset VALID 3 mm left or the rear-right receiver 2.8 mm rearward (SLOT1 needs no offset), lift to 70 mm total, then withdraw 110 mm forward. Reassembly reverses this sequence. H2 tool reserves use long vertical shafts at the front holes and a short L-key pointing forward at rear holes after VALID is removed. Actual key insertion, rotation, hand room and connector/cable effects remain unqualified.

## Verification and manufacturing limits

A29 passes changed-part static checks, 519 sampled service positions, four tool envelopes, five maximum-diameter rod envelopes, 132 cover positions and 396 selector/card positions. The inherited comparison preserves 2,753 body summaries; reopening the saved file matches 2,776 visible summaries. Base Boolean changes are confined to Voice mounting bosses, X137.1–196.9 / Z3–12, leaving the front-wall microphone interface unchanged. The MIC FFC spare volume remains clear. Old aperture-fill probes pass. These are sampled nominal geometry checks, not continuous collision proof, exact topology proof, strength, acoustic or optical acceptance.

The three receivers have short open bores and exposed joints for finishing. Print orientation, support removal around the inclined cups, thin rim fit, board-edge locator tolerance and retention need slicer review and coupons before any release. No A29 STL/G-code is supplied as a manufacturing release. R29/S01 remains the separate conditional N3/B3 trial package; its toolpaths must not be used for changed R30 parts.

A26 intersected LEDs/resistors, a support and screw heads; A27 intersected header pins; A28 cleared static checks but its crossbar was rejected during service planning. A29 separates that crossbar. Its first two sampled service attempts collided with button/header geometry; the staged offsets above clear those checked bodies. Original natives, executed sources and raw failed checks remain in the evidence folders. All named maintained models are retained in Git/LFS and the private Fusion project. Exact final rod/adhesive parts, actual plug envelopes, powered optics and printed assembly tests remain open.
