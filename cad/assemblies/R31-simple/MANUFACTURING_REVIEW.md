# A11 per-part manufacturing review

[中文](MANUFACTURING_REVIEW.zh-CN.md)

Use the [A11 nine-plate labeled set](manufacturing/A11-labeled/README.md). All A10 print orientations and placements are retained; 46 meshes gain shallow recessed IDs and 87 remain byte-identical. The table below retains A09 orientation provenance; current mesh hashes and ID mappings are in A11 parts.csv, packing.json and ASSEMBLY_IDS.md.

The 133 current printed bodies are individually mapped below to Fusion identities, selected orientation and actual slice representatives. Unchanged bodies inherit A06 records; idlers lie flat, A07 replaces three drum gears, and A08 replaces two bases and removes ten independent members. All current orientations have zero generated Support paths. Bridge paths are not support; slicing does not prove bridge quality, dimensional fit or load capacity.

[Full transforms, hashes and slice associations](manufacturing/A09-candidate/evidence/part-orientations.json)

Profile: X1 Carbon, PLA, 0.4 mm nozzle, 0.16 mm layers, four walls, Textured PEI. Automatic support remains enabled to expose support demand. The metadata field support_used reflects the enabled setting; conclusions use actual Support paths and feature time. No printer was connected, no job sent and no prototype fabricated.

| Functional group | Retention, consolidation and fit decision |
|---|---|
| leaf | Retain functional thin leaf and hinge; print broad face down. Check 0.5 mm leaf flex, hinge fit and release timing. |
| drum | Retain 24 leaf pivots and D bore; flat disk orientation. Check pin fits, shaft fit and leaf spacing. |
| motor | Retain the functional 20-tooth profile and motor shaft interface; flat print. Check actual motor shaft fit. |
| gear | A07 removes outer clamp hub and six total fasteners; flat face down. D bore and 3.875 mm axial length retained; check axial bond, torque and thin bearing neck. |
| idler | Flat orientation replaces upright tooth-edge seating. Retain tooth geometry and bearing bore; check bearing fit and backlash. |
| index | One round D-bore hub with rectangular magnet pocket replaces cap/clamp stack. Check glue retention and Hall threshold. |
| cover | Flat cover with through openings; retain separate for wiring/service. Check warpage and later keycap/LED clearance. |
| mic | Open rectangular keeper retains front MIC without trapping FFC. Check acoustic seal and actual cable insertion. |
| hall | Flat windowed sensor backing; avoid clamp stack. Check actual board/formed leads and magnetic datum. |
| driver | Plain rectangular board pad; no bespoke cage. Check board underside clearance and adhesive compatibility. |
| reader | Flat vertical reader backing preserves antenna placement. Check actual RC522 outline and RF spacing. |
| base | Two integral floor/wall/post halves; floor on bed. Short seam locators replace separate walls/splice. Check bottom flatness, USB roof bridge and seam bond. |
| beam | Straight beam with local switch-lead recess and locators; separate from posts avoids large unsupported span. Check PCB seating, recess and key force. |
| splice | One flat control-beam splice; retained because each beam fits the bed independently. Check bond strength. |
| flipleft | Flat load-bearing plate with motor/bearing/idler holes; flat print. Check 10.2 mm bearing seat, axis alignment and bending. |
| flipright | Straight rectangular column with bearing bore; flat print. Check bearing retention and lateral stiffness. |
| flipbottom | Plain bottom beam spaces the two flip supports. Retain separate for shaft alignment and glue assembly. |
| fliptop | Straight removable top beam with necessary release tongue and two locators. Check 3.0/3.4 mm pin/seat fit and release timing. |
| shelf | Straight horizontal plate supports Hall backing; keep separate for adjustment. Check alignment and glue area. |
| nfcguide | Straight back, rails and bottom stop; no latch. Nominal 32.6 mm width and 3.6 mm depth for 32 x 3 mm card; check sliding fit. |
| nfcfront | One flat front retainer is separate to avoid a supported closed channel. Bond after checking card fit. |
| nfccard | 32 x 60 x 3 mm card with Ø26 x 2 mm pocket and 1 mm floor; sticker installation deferred. Check flatness and RF after a tag is fitted. |

| ID | Fusion body path | Group | Print bounds mm | Up axis | Slice representative | Support paths |
|---|---|---|---|---|---|---|
| R31-P001 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_09 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 8.3e-19, -0.26, 0.97 | R31-P001 | 0 |
| R31-P002 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_10 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 0, 1 | R31-P001 | 0 |
| R31-P003 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_11 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P004 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_12 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.1e-15, 0.87, 0.5 | R31-P001 | 0 |
| R31-P005 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_13 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P006 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_14 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P007 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_15 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P008 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_16 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -4.9e-16, 0.26, 0.97 | R31-P001 | 0 |
| R31-P009 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_17 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P010 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_18 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -7.2e-16, 0.5, 0.87 | R31-P001 | 0 |
| R31-P011 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_19 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -9.2e-16, 0.71, 0.71 | R31-P011 | 0 |
| R31-P012 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_20 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, 0.26 | R31-P012 | 0 |
| R31-P013 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_21 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P014 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_22 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P015 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_23 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P016 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_24 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P017 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_25 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P018 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_26 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P019 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_27 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, -0.26 | R31-P019 | 0 |
| R31-P020 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_28 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 6.4e-16, -0.97, 0.26 | R31-P001 | 0 |
| R31-P021 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_29 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P021 | 0 |
| R31-P022 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_30 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 5.6e-16, -0.87, 0.5 | R31-P001 | 0 |
| R31-P023 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_31 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 4.1e-16, -0.71, 0.71 | R31-P019 | 0 |
| R31-P024 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_32 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 2.2e-16, -0.5, 0.87 | R31-P001 | 0 |
| R31-P025 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_09 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 8.3e-19, -0.26, 0.97 | R31-P001 | 0 |
| R31-P026 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_10 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 0, 1 | R31-P001 | 0 |
| R31-P027 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_11 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P028 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_12 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.1e-15, 0.87, 0.5 | R31-P001 | 0 |
| R31-P029 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_13 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P030 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_14 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P031 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_15 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P032 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_16 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -4.9e-16, 0.26, 0.97 | R31-P001 | 0 |
| R31-P033 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_17 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P034 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_18 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -7.2e-16, 0.5, 0.87 | R31-P001 | 0 |
| R31-P035 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_19 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -9.2e-16, 0.71, 0.71 | R31-P011 | 0 |
| R31-P036 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_20 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, 0.26 | R31-P012 | 0 |
| R31-P037 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_21 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P038 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_22 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P039 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_23 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P040 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_24 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P041 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_25 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P042 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_26 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P043 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_27 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, -0.26 | R31-P019 | 0 |
| R31-P044 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_28 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 6.4e-16, -0.97, 0.26 | R31-P001 | 0 |
| R31-P045 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_29 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P021 | 0 |
| R31-P046 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_30 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 5.6e-16, -0.87, 0.5 | R31-P001 | 0 |
| R31-P047 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_31 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 4.1e-16, -0.71, 0.71 | R31-P019 | 0 |
| R31-P048 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_32 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 2.2e-16, -0.5, 0.87 | R31-P001 | 0 |
| R31-P049 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_09 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 8.3e-19, -0.26, 0.97 | R31-P001 | 0 |
| R31-P050 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_10 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 0, 1 | R31-P001 | 0 |
| R31-P051 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_11 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P052 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_12 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.1e-15, 0.87, 0.5 | R31-P001 | 0 |
| R31-P053 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_13 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P054 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_14 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P055 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_15 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P056 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_16 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -4.9e-16, 0.26, 0.97 | R31-P001 | 0 |
| R31-P057 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_17 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P058 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_18 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -7.2e-16, 0.5, 0.87 | R31-P001 | 0 |
| R31-P059 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_19 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -9.2e-16, 0.71, 0.71 | R31-P011 | 0 |
| R31-P060 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_20 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, 0.26 | R31-P012 | 0 |
| R31-P061 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_21 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P062 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_22 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P063 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_23 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P064 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_24 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P065 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_25 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P066 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_26 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P067 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_27 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, -0.26 | R31-P019 | 0 |
| R31-P068 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_28 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 6.4e-16, -0.97, 0.26 | R31-P001 | 0 |
| R31-P069 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_29 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P021 | 0 |
| R31-P070 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_30 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 5.6e-16, -0.87, 0.5 | R31-P001 | 0 |
| R31-P071 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_31 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 4.1e-16, -0.71, 0.71 | R31-P019 | 0 |
| R31-P072 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_32 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 2.2e-16, -0.5, 0.87 | R31-P001 | 0 |
| R31-P073 | `AD-R19_DRUM_L_S1:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P074 | `AD-R19_DRUM_R_S1:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P075 | `AD-R19_GEAR_MOTOR_S1:1/MOTOR_20T` | motor | 22.00 × 22.00 × 2.00 | 1, 0, 0 | R31-P075 | 0 |
| R31-P076 | `AD-R19_GEAR_DRUM_S1:1/DRUM_60T` | gear | 62.00 × 62.00 × 3.88 | 1, 0, 0 | drum-flat | 0 |
| R31-P077 | `AD-R19_DRUM_L_S2:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P078 | `AD-R19_DRUM_R_S2:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P079 | `AD-R19_GEAR_MOTOR_S2:1/MOTOR_20T` | motor | 22.00 × 22.00 × 2.00 | 1, 0, 0 | R31-P075 | 0 |
| R31-P080 | `AD-R19_GEAR_DRUM_S2:1/DRUM_60T` | gear | 62.00 × 62.00 × 3.88 | 1, 0, 0 | drum-flat | 0 |
| R31-P081 | `AD-R19_DRUM_L_S3:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P082 | `AD-R19_DRUM_R_S3:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P083 | `AD-R19_GEAR_MOTOR_S3:1/MOTOR_20T` | motor | 22.00 × 22.00 × 2.00 | 1, 0, 0 | R31-P075 | 0 |
| R31-P084 | `AD-R19_GEAR_DRUM_S3:1/DRUM_60T` | gear | 62.00 × 62.00 × 3.88 | 1, 0, 0 | drum-flat | 0 |
| R31-P085 | `AD-R20_GEAR_IDLER_S1:1/IDLER_24T` | idler | 26.00 × 26.00 × 2.50 | 1, 0, 0 | R31-P085_face_up | 0 |
| R31-P086 | `AD-R20_GEAR_IDLER_S2:1/IDLER_24T` | idler | 26.00 × 26.00 × 2.50 | 1, 0, 0 | R31-P085_face_up | 0 |
| R31-P087 | `AD-R20_GEAR_IDLER_S3:1/IDLER_24T` | idler | 26.00 × 26.00 × 2.50 | 1, 0, 0 | R31-P085_face_up | 0 |
| R31-P088 | `AD-R26_INDEX_HUB_S1:1/Index_hub_with_keyed_magnet_well` | index | 20.00 × 20.00 × 6.25 | 1, 0, 0 | R31-P088 | 0 |
| R31-P089 | `AD-R26_INDEX_HUB_S2:1/Index_hub_with_keyed_magnet_well` | index | 20.00 × 20.00 × 6.25 | 1, 0, 0 | R31-P088 | 0 |
| R31-P090 | `AD-R26_INDEX_HUB_S3:1/Index_hub_with_keyed_magnet_well` | index | 20.00 × 20.00 × 6.25 | 1, 0, 0 | R31-P088 | 0 |
| R31-P091 | `AD-R30A14_FRONT_L:1/FRONT_L` | cover | 180.70 × 95.80 × 4.00 | 0, 0, 1 | R31-P091 | 0 |
| R31-P092 | `AD-R30A14_REAR_L:1/REAR_L` | cover | 180.70 × 85.30 × 4.00 | 0, 0, 1 | R31-P092 | 0 |
| R31-P093 | `AD-R30A14_REAR_R:1/REAR_R` | cover | 180.70 × 85.30 × 4.00 | 0, 0, 1 | R31-P093 | 0 |
| R31-P094 | `AD-R30A15_MIC_KEEPER:1/MIC_KEEPER` | mic | 24.00 × 19.00 × 4.90 | 0, -1, 0 | R31-P094 | 0 |
| R31-P095 | `AD-R30A16_HALL_KEEPER_S1:1/HALL_KEEPER_S1` | hall | 28.00 × 17.00 × 2.50 | 1, 0, 0 | R31-P095 | 0 |
| R31-P096 | `AD-R30A16_HALL_KEEPER_S2:1/HALL_KEEPER_S2` | hall | 28.00 × 17.00 × 2.50 | 1, 0, 0 | R31-P095 | 0 |
| R31-P097 | `AD-R30A16_HALL_KEEPER_S3:1/HALL_KEEPER_S3` | hall | 28.00 × 17.00 × 2.50 | 1, 0, 0 | R31-P095 | 0 |
| R31-P098 | `AD-R30A21_DRIVER_CARRIER_S1:1/DRIVER_CARRIER_S1` | driver | 40.00 × 39.00 × 7.60 | 0, 0, 1 | R31-P098 | 0 |
| R31-P099 | `AD-R30A21_DRIVER_CARRIER_S2:1/DRIVER_CARRIER_S2` | driver | 40.00 × 39.00 × 7.60 | 0, 0, 1 | R31-P098 | 0 |
| R31-P100 | `AD-R30A21_DRIVER_CARRIER_S3:1/DRIVER_CARRIER_S3` | driver | 40.00 × 39.00 × 7.60 | 0, 0, 1 | R31-P098 | 0 |
| R31-P101 | `AD-R30A25_READER_FRAME_S1:1/READER_FRAME_S1` | reader | 46.00 × 65.00 × 3.00 | 0, 1, 0 | R31-P101 | 0 |
| R31-P102 | `AD-R30A25_READER_FRAME_S2:1/READER_FRAME_S2` | reader | 46.00 × 65.00 × 3.00 | 0, 1, 0 | R31-P101 | 0 |
| R31-P103 | `AD-R30A25_READER_FRAME_S3:1/READER_FRAME_S3` | reader | 46.00 × 65.00 × 3.00 | 0, 1, 0 | R31-P101 | 0 |
| R31-P104 | `AD-R30A29_FRONT_R:1/FRONT_R` | cover | 180.70 × 95.80 × 4.00 | 0, 0, 1 | R31-P104 | 0 |
| R31-P105 | `AD-R30A34_BASE_L:1/BASE_L` | base | 182.90 × 181.60 × 68.00 | 0, 0, 1 | base-L | 0 |
| R31-P106 | `AD-R30A34_BASE_R:1/BASE_R` | base | 180.70 × 181.60 × 68.00 | 0, 0, 1 | base-R | 0 |
| R31-P117 | `AD-R31_CONTROL_BEAM_1:1/CONTROL_BEAM_1` | beam | 149.90 × 17.00 × 11.80 | 0, 0, 1 | R31-P117 | 0 |
| R31-P118 | `AD-R31_CONTROL_BEAM_2:1/CONTROL_BEAM_2` | beam | 175.90 × 17.00 × 11.80 | 0, 0, 1 | control-beam-2 | 0 |
| R31-P119 | `AD-R31_CONTROL_BEAM_GLUE_SPLICE:1/CONTROL_BEAM_GLUE_SPLICE` | splice | 30.00 × 17.00 × 3.00 | 0, 0, 1 | R31-P119 | 0 |
| R31-P120 | `AD-R31_FLIP_LEFT_PLATE_1:1/FLIP_LEFT_PLATE_1` | flipleft | 48.00 × 142.00 × 3.80 | 1, 0, 0 | R31-P120 | 0 |
| R31-P121 | `AD-R31_FLIP_RIGHT_COLUMN_1:1/FLIP_RIGHT_COLUMN_1` | flipright | 20.00 × 142.00 × 3.85 | 1, 0, 0 | R31-P121 | 0 |
| R31-P122 | `AD-R31_FLIP_BOTTOM_BEAM_1:1/FLIP_BOTTOM_BEAM_1` | flipbottom | 82.70 × 20.00 × 5.00 | 0, 0, 1 | R31-P122 | 0 |
| R31-P123 | `AD-R31_FLIP_TOP_BEAM_1:1/FLIP_TOP_BEAM_1` | fliptop | 98.00 × 11.40 × 15.00 | 0, 0, -1 | R31-P123 | 0 |
| R31-P124 | `AD-R31_HALL_SHELF_1:1/HALL_SHELF_1` | shelf | 12.19 × 16.50 × 2.93 | 0, 0, 1 | R31-P124 | 0 |
| R31-P125 | `AD-R31_FLIP_LEFT_PLATE_2:1/FLIP_LEFT_PLATE_2` | flipleft | 48.00 × 142.00 × 3.80 | 1, 0, 0 | R31-P120 | 0 |
| R31-P126 | `AD-R31_FLIP_RIGHT_COLUMN_2:1/FLIP_RIGHT_COLUMN_2` | flipright | 20.00 × 142.00 × 3.85 | 1, 0, 0 | R31-P121 | 0 |
| R31-P127 | `AD-R31_FLIP_BOTTOM_BEAM_2:1/FLIP_BOTTOM_BEAM_2` | flipbottom | 82.70 × 20.00 × 5.00 | 0, 0, 1 | R31-P122 | 0 |
| R31-P128 | `AD-R31_FLIP_TOP_BEAM_2:1/FLIP_TOP_BEAM_2` | fliptop | 98.00 × 11.40 × 15.00 | 0, 0, -1 | R31-P123 | 0 |
| R31-P129 | `AD-R31_HALL_SHELF_2:1/HALL_SHELF_2` | shelf | 12.19 × 16.50 × 2.93 | 0, 0, 1 | R31-P124 | 0 |
| R31-P130 | `AD-R31_FLIP_LEFT_PLATE_3:1/FLIP_LEFT_PLATE_3` | flipleft | 48.00 × 142.00 × 3.80 | 1, 0, 0 | R31-P120 | 0 |
| R31-P131 | `AD-R31_FLIP_RIGHT_COLUMN_3:1/FLIP_RIGHT_COLUMN_3` | flipright | 20.00 × 142.00 × 3.85 | 1, 0, 0 | R31-P121 | 0 |
| R31-P132 | `AD-R31_FLIP_BOTTOM_BEAM_3:1/FLIP_BOTTOM_BEAM_3` | flipbottom | 82.70 × 20.00 × 5.00 | 0, 0, 1 | R31-P122 | 0 |
| R31-P133 | `AD-R31_FLIP_TOP_BEAM_3:1/FLIP_TOP_BEAM_3` | fliptop | 98.00 × 11.40 × 15.00 | 0, 0, -1 | R31-P123 | 0 |
| R31-P134 | `AD-R31_HALL_SHELF_3:1/HALL_SHELF_3` | shelf | 12.19 × 16.50 × 2.93 | 0, 0, 1 | R31-P124 | 0 |
| R31-P135 | `AD-R31_NFC_GUIDE_1:1/NFC_GUIDE_1` | nfcguide | 38.00 × 69.00 × 8.00 | 0, -1, 0 | R31-P135 | 0 |
| R31-P136 | `AD-R31_NFC_FRONT_PLATE_1:1/NFC_FRONT_PLATE_1` | nfcfront | 38.00 × 41.00 × 2.00 | 0, 1, 0 | R31-P136 | 0 |
| R31-P137 | `AD-R31_NFC_CARD_1:1/NFC_CARD_1` | nfccard | 32.00 × 60.00 × 3.00 | 0, 1, 0 | R31-P137 | 0 |
| R31-P138 | `AD-R31_NFC_GUIDE_2:1/NFC_GUIDE_2` | nfcguide | 38.00 × 69.00 × 8.00 | 0, -1, 0 | R31-P135 | 0 |
| R31-P139 | `AD-R31_NFC_FRONT_PLATE_2:1/NFC_FRONT_PLATE_2` | nfcfront | 38.00 × 41.00 × 2.00 | 0, 1, 0 | R31-P136 | 0 |
| R31-P140 | `AD-R31_NFC_CARD_2:1/NFC_CARD_2` | nfccard | 32.00 × 60.00 × 3.00 | 0, 1, 0 | R31-P137 | 0 |
| R31-P141 | `AD-R31_NFC_GUIDE_3:1/NFC_GUIDE_3` | nfcguide | 38.00 × 69.00 × 8.00 | 0, -1, 0 | R31-P135 | 0 |
| R31-P142 | `AD-R31_NFC_FRONT_PLATE_3:1/NFC_FRONT_PLATE_3` | nfcfront | 38.00 × 41.00 × 2.00 | 0, 1, 0 | R31-P136 | 0 |
| R31-P143 | `AD-R31_NFC_CARD_3:1/NFC_CARD_3` | nfccard | 32.00 × 60.00 × 3.00 | 0, 1, 0 | R31-P137 | 0 |

Base assembly: rest both halves on a common flat surface. Two 6 mm wide floor-edge bumps project 2.2 mm into open-edge notches, with nominal 0.2 mm lateral clearance per side and 0.25 mm end clearance. Bond the single middle seam after locating. Floors, walls, PCB standoffs and control posts print integrally; the old underside splice is removed. Adhesive choice, shrinkage and actual fit remain unqualified.

A09: Master raised land removed; control-beam-2 freshly sliced, 20.0 g, zero Support paths. The other 132 printed bodies inherit unchanged geometry evidence.
