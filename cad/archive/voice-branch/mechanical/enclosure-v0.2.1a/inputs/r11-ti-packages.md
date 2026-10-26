# R11 TI package integration / TI 封装集成

R11 adds seven fitted IC placements from four TI-linked Ultra Librarian STEP sources. The eleven-part terms/CAPTCHA batch was explicitly authorized by the user. Four archives were actually obtained; seven remain unresolved. No account was created, purchase made or electrical part substituted.

| BOM MPN | PCB references | Downloaded model | Evidence class |
|---|---|---|---|
| SN74LVC125AD | mainboard:U4 | D0014A.stp | Exact MPN displayed by TI-linked provider |
| TPS259630DDAR | mainboard:U5 | DDA0008E.stp | TI family link displays TPS259620DDAR; package reference only |
| TPS2553DBVR-1 | mainboard:U7 | DBV0006A.stp | Exact MPN displayed by TI-linked provider |
| TPD2E2U06DRLR | mainboard:U9/U10; voice-a:U4/U5 | DRL0005A.stp | Exact MPN displayed by TI-linked provider |

TI's [TPS2596 datasheet](https://www.ti.com/lit/ds/symlink/tps2596.pdf) lists TPS259620DDA and TPS259630DDA in the same 8-pin DDA package family. This supports a package reference, not a claim that the downloaded MPN is TPS259630DDAR. The 1.7 mm model height replaces an approximately 1.1 mm generic HTSOP envelope; original bytes and both models are retained. The source thermal-pad surface and solder stand-off are not physical solder-joint qualification.

All source bodies are rigidly placed at the audited PCB coordinates and seating planes. Pin numbering follows the TI top-view convention, with pin 1 at local −X,+Y; source B-Rep bodies do not themselves contain electrical pin assignments. Mainboard orientation adds 90° to the native footprint rotation. Voice A uses the audited local orientation. Original generic parts are hidden, not deleted.

The native F3D was exported, reopened and checked:

- 56 new bodies against 2182 other visible bodies: no intersection above 0.005 mm³ and no geometry-check errors.
- Seven placement centers and seating planes agree within 0.000001 mm numerical tolerance.
- All 48 outer leads have positive bounding projection overlap with their assigned native pads. The projection uses the lowest 0.05 mm lead section, accommodating curved/sloped source lead bottoms. It is a placement check, not solder/contact or electrical validation.
- 72 leaves, three 4 mm reading-leaf gaps and three 12 mm NFC exposures remain.
- Main and Voice A native top views were visually reviewed. Cloud identity and version are in `cad/fusion/r11-active-document.json`.

Source ZIPs, STEP files, readmes, hashes and per-part provenance are under `cad/vendor/ti-ultralibrarian/`. The provider permits design integration; do not redistribute the files as a standalone commercial CAD library. Full initial assembly, remaining exact CAD coverage, FFC pin-order resolution, complete harnesses, latches, acoustics, optics and physical validation remain open. Earlier Word/PDF requirements have not been reissued.

## 中文

R11 通过四个 TI 关联 Ultra Librarian STEP 来源，增加七处应装 IC 放置。用户已明确批准 11 种器件的条款及 CAPTCHA 批次；目前实际取得 4 个压缩包，7 项仍未取得。未创建账号、采购或替换电气料号。

上表中三个来源显示准确 BOM 料号。TPS2596 系列链接显示的是 TPS259620DDAR，BOM 则为 TPS259630DDAR。TI 数据手册把两者列为同一 DDA 8 引脚封装系列，因此只作为系列封装参考，不冒充准确料号下载。该模型高 1.7 mm，替换原约 1.1 mm 的通用 HTSOP 包络；原始文件和旧模型均保留。散热焊盘及焊料高度尚未实物验证。

所有源实体仅做刚性定位，位置和贴板平面来自已审计 PCB。引脚编号按 TI 顶视约定，1 脚为局部 −X,+Y；B-Rep 本身没有电气引脚信息。主板方向在原生角度上加 90°，Voice A 按其审计坐标。旧通用器件隐藏而非删除。

原生 F3D 导出并重开后：56 个新增实体对 2182 个其余可见实体，无超过 0.005 mm³ 的相交及几何计算错误；七处中心和贴板面在 0.000001 mm 数值容差内对应；48 个外侧引脚底部 0.05 mm 截层的边界投影均与对应原生焊盘有正重叠。该方法适用于斜面/圆弧引脚底部，只检查放置，不能证明焊接、电接触或电路有效。72 片翻片、3 处 4 mm 阅读下缘间隙和 3 处 12 mm NFC 外露保持。主板、Voice A 俯视图已目视检查，云端身份及版本保存在 `cad/fusion/r11-active-document.json`。

ZIP、STEP、说明、哈希和逐项来源保存在 `cad/vendor/ti-ultralibrarian/`。许可允许设计集成，不可单独组成商业 CAD 库分发。完整首轮总成、其余准确型号模型、FFC 线序、线束、锁止、声道、导光和实物验收仍未完成。原 Word/PDF 需求文件没有重新签发。
