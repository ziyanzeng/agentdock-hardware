# H02 / A39 — developed microphone ribbon candidate

**A43 current decision:** no dedicated tie/ribbon fixtures. A41 caps/posts are withdrawn and the right base restored to A40. The A39 route below remains a reference; contact mapping, actual length, bend and service behavior await real assembly, without new holders.

[中文](MIC_FFC_ROUTING.zh-CN.md) · [Interface audit](HARNESS_INTERFACES.md) · [Native](native/AgentDock_R30_A39_MicRibbon.f3d)

A39 adds one lightweight, nonprintable MIC cable reference to a separately named A38 copy. All 2,751 B-Rep body summaries remain unchanged. The 18,317,649-byte archive reopens locally and from private Fusion v1 with matching body summaries and mesh geometry, zero hidden geometry and no embedded prior assemblies. This is a routing candidate; it does not qualify a cable, bend radius, connector engagement or retaining arrangement.

## Geometry and length

The old H01 S ribbon was rejected because its prescribed surface required different edge lengths. H02 instead develops the flat strip over finite-radius cylinders. With material tangent D, width W, N = D × W and bend-axis angle γ, set A = cosγ D + sinγ W, B = sinγ D − cosγ W, t = s cosγ + u sinγ, q = s sinγ − u cosγ. The bend surface is O + t A + R sin(q/R) B + σR[1−cos(q/R)]N, with tangent planes at its ends. This preserves the flat material metric analytically; sampled finite differences check the implementation. It is not a stress or fatigue model.

Connector mouth references are Voice J9 (196.4, 38, 14.7) and MIC J1 (228.9, 5.6, 21.5) mm. They are conservative outer STEP boundaries, not measured contact/insertion planes. The route reserves a full-width 8 mm straight section at each mouth. Four folds use radii 4, 6, 4 and 8.5 mm. **The 4 mm minimum is a design assumption, not an accepted manufacturer limit.** The 6 mm width / 0.35 mm thickness clearance study adds 0.1 mm padding and a curvature-discretization allowance. The displayed closed mesh uses 6 mm width and 0.27 mm thickness; it represents reserved space rather than exact cable/stiffener geometry.

The proposed procurement candidate is Molex **0150200104**, 10 ways, 0.5 mm pitch, gold, Type D opposite-face contacts, 127±4 mm total length. The product page has limited-catalog status; live stock and delivery have not been checked. No order or BOM change was made. [Molex product](https://www.molex.com/en-us/products/part-detail/150200104), [sales drawing SD-15020-001 PSD001 F](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/150/15020/150200175_sd.pdf).

The visible 119 mm external route illustrates 127 mm minus an **assumed combined** 8 mm engagement. It does not assert 4 mm insertion per connector. CAD reserves a continuous external-length family from 115 to 127 mm by changing the U-loop height. Measure actual total length and both engagements before accepting reach. A 131 mm external route intersects the S2 right bridge reserve. The 76 mm H01 candidate is not carried forward for this selected route; the finite search is not proof that every possible shorter route is impossible.

## Recorded checks

| Evidence | Result and limit |
|---|---|
| H02 search | 31 bounded candidates in the tested fold family; no global optimum claimed |
| Tight return family | 13 conservative nonlocal patch overlaps per length; rejected for insufficient margin, not proven material intersection |
| Wider return family | Five 115/119/123/127/131 mm shapes pass nonlocal box separation; 131 mm fails native support clearance |
| Continuous 115–127 mm reserve | 232 inflated boxes clear fixed solids, excluding the two intended connector engagements |
| S2 module service | 136 rigid samples clear the family reserve; selector/REC leads disconnected, MIC shape held fixed |
| Controls and covers | 546 selector/card, 26 REC and 132 front/rear-cover samples clear the same reserve; cover clips assumed released |
| Mesh | 2,880 nodes / 5,756 triangles; closed, consistently oriented edges; rounded native geometry hash matches local/cloud reopen |

Raw records are under `evidence/H02/` and `evidence/A39/`. Nonlocal separation excludes material-domain neighbors within 3 mm; this is not a general triangle self-intersection test. Motion samples do not prove continuous collision freedom. The unchanged MIC stays on the base front wall, so normal cover removal does not disconnect it.

## Remaining work

Qualify actual pin mapping/continuity before power, connector engagement and latch operation, static bend limits, stiffeners, retaining/strain-relief method, full connected assembly and acoustic/electrical performance. No cable restraint has been added; the free shape is not self-supporting by assumption. The main/Voice 30-way FFC and other harnesses still need complete routes. A39 adds no printable part or fastener and no new slicing package. Physical acceptance remains false.
