# R29 trial status / 试件状态

**Digital geometry screening and conditional S01 slicing passed; candidate for physical print trials. Not a validated latch or production release.**

- N3: 3 assembled solids, no static part overlap; 91 prescribed card withdrawal positions clear the guide and the released locking nose. The locked nose obstructs withdrawal as intended. Latch deflection is prescribed/estimated, not a force or strain simulation.
- B3: 81 slider positions (0–8 mm at 0.1 mm increments) clear fixed parts. 105 prescribed follower positions stay within the nominal guard allocation; target latched switch depression 1.30 mm. Automatic branch routing and actual electrical thresholds are untested.
- B3's free return spring overlaps the slider hook by 9 mm³ in the undeformed reference assembly. This is the documented preload engagement, not a validated deformed spring model. No other assembled-part overlap remains.
- Both prototypes inserted at all three R26 slot centers have no checked solid interference after the explicit local lid changes. The lid test coupon is a replacement patch, not an additional solid in the whole enclosure. Wire-clearance reference tubes are excluded from this Boolean comparison; actual harness routing remains a physical check.
- 22 distinct STL parts passed closed-manifold, single-shell, consistent-winding and positive-volume checks. Mesh bounds agree with Fusion within 0.01 mm. Four generic millimetre 3MF plates were reopened structurally and verified: N3, B3, S10, S14. No G-code, machine profile or slicer acceptance is implied.
- Native assemblies were reimported for the checks. All source/derivative hashes are recorded by the CAD catalog. The R26 source is unchanged.

**数字几何筛查及S01条件切片已通过，可进入打印试验；尚未通过实物锁止、寿命或制造验收。**

NFC有91个规定抽卡位置检查；按钮有81个滑块位置和105个随动路径位置检查。三槽总装在明确的局部上盖修改后无已检查实体干涉。回位弹簧与滑块挂钩的9 mm³交叠是自由弹簧装配预压示意，不是变形仿真；其余静态干涉已消除。22种STL均为闭合单壳且单位/尺寸核对通过，4套3MF只含几何，不代表切片或实物成功。

Actual print material/nozzle, fits, automatic push-push routing, return force/creep, switch actuation/release, NFC sticker fit and mounted usability remain physical test gates. Follow the bilingual README and record failures before integrating into R26.

实际材料/喷嘴、配合、自动选路、弹力/蠕变、开关通断、NFC贴片和装机操作仍需实测。遵照中英文说明记录结果，通过评审后才并入整机。

## S01 slicing update / 条件切片更新

[S01](slicing/S01-P1S-PLA-04/README.md) contains four real sliced outputs and four editable projects for P1S / Generic PLA / standard 0.4 mm / Textured PEI Plate. ZIP CRC, embedded G-code MD5, instance count, configurations, bed bounds and sampled thin-feature paths passed; final slicer logs contain no warnings. N3 and B3 were reopened in Bambu Studio Preview. The 1.0 mm spring uses two widened paths; 1.2/1.4 mm use three at the checked layer. N3 latch print orientation changed, native geometry did not. See the [toolpath evidence](slicing/S01-P1S-PLA-04/evidence/toolpath-qa.json).

S01已输出4套真实G-code 3MF与4套可编辑工程，条件为P1S／PLA／标准0.4喷嘴／纹理PEI。文件、配置、件数、床面边界与薄臂抽查通过，无最终切片警告；N3/B3已在切片器重开预览。1.0弹簧为两条加宽线，1.2/1.4为三条。只改变N3弹臂打印方向，未修改原生几何。学校实际材料、喷嘴和热床须核对；此更新不关闭任何实物验收缺口。
