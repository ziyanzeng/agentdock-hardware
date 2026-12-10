# R29 integrable prototypes and CAD registry / 可集成试件与 CAD 管理

User direction, 2026-10-26: isolated trials must retain the full-design spatial constraints so successful parts can be adopted. Replace R28's oversized push-push benches. NFC uses an open-front rectangular slot, a positive insertion stop and a top-operated release. The long-travel button must include the existing electrical detector and its mechanical transmission, overtravel stops and observable continuity tests. Prefer printed compliance over purchased springs.

Create the canonical `cad/` directory in the main AgentDock hardware checkout. Preserve all existing native Fusion archives, their source paths and hashes; distinguish historical/rejected/reference/current/prototype files. Keep the R26 whole-device baseline and v0.2.0 Voice electrical authority unchanged. Git changes are local; no push/merge is authorized. Record native generation, integration envelopes, actual checks and physical test gaps. Do not treat a compact model as proven mechanism operation.

用户要求原型遵守整机空间，成功后可采纳；废弃 R28 大底板作为装机候选。NFC 使用正面开放的长方形槽、插到底后的正向锁止、槽口上方释放机构。按钮须纳入现有检测开关、机械传力、过行程保护及可观察的通断测试，优先打印弹性件。

在主工作区建立统一 cad 目录，保留历次 Fusion 原生档案及来源哈希，区分历史、拒绝、参考、当前总装和独立试件。R26 总装及数字语音电路基线不因文件管理改变。本次仅本地 Git 管理，不推送或合并。尺寸、原生建模和数字检查不代替实物动作验证。

## Results / 本轮结果

Created local branch `cad/r29-integrable-prototypes` in the main hardware checkout. Preserved 56 earlier F3D/F3Z archives and their source hashes, linked mechanical review material, and compressed STEP reference exports. During the overloaded Fusion session, copied 210 disk recovery archives plus 36 cloud-cache native files before attempting recovery. The requested force-quit was not performed: automatic review rejected the action, the user declined termination, then Fusion recovered. At the user's direction, all 153 then-open documents were exported individually and closed, including unsaved documents and complete existing feature histories. Later short-lived work documents were also saved/closed; the session registry records each attempt. No body-shape deduplication was used. Hashes and ZIP-entry CRC checks supplement native export confirmation; they do not assert physical correctness. Native archive CRC support uses the installed Zstandard library for method 93.

R29 N3: 42×45×4 card, 33 insertion/12 exposure; open front, side-edge guides, positive hook and 2.2 mm top-paddle release. R29 B3: 24×24 cap, 8 mm stroke, 5.5 mm stable difference, compact printed return spring, printed follower/cam, actual NKK FB15ANEP4 detector interface, independent stops and 3 mm lid coupon. Three return spring thicknesses (1.0/1.2/1.4) share the mounting interface. Explicit candidate lid edits are retained in the fit-review derivative, not the R26 baseline.

Digital results: no unaccounted static interference; one documented 9 mm³ free-spring/preload-hook overlap remains. All 81 button slider positions and 91 released-card positions checked clear. The 105-point prescribed follower study is geometric, not an automatic mechanism/force simulation. Three-slot R26 solid fit checks pass after candidate lid changes. 22 STL types passed single closed-shell/winding/volume/bounds checks; four generic millimetre 3MF plates were created. Physical material/nozzle, force, branch routing, creep, lifetime, switch thresholds and NFC sticker fit remain untested. `tools/hw.py check` passes repository consistency only; fabrication remains review-only.

Git LFS installed and configured **only for this repository** for native/STEP/mesh binaries. No remote push or electrical-baseline change. Subsequent Fusion operations now export before closing their own designs and close read-only imports promptly; final UI returned to Home with no design tabs. Bilingual trial instructions and local review HTML are under `cad/prototypes/R29-integrable/`.

已在主硬件工作区建立独立本地CAD分支，保留56份历史原生档案。Fusion内存过载期间先复制210份自动恢复档案和36份本机缓存原生文件；没有执行强退（自动审批拒绝，用户也选择暂不终止，随后应用恢复）。按用户要求逐份完整导出了当时153个打开文档后关闭，没有按实体外观去重。之后短暂打开的工作文档同样保存/关闭，索引记录全部过程。

N3保持卡片与安装尺寸、正面开放、顶端拨片释放；B3保持24×24操作面、8 mm总行程及5.5 mm稳定高差，纳入打印弹簧、凸轮随动结构、真实NKK检测接口和独立止挡。三种厚度弹簧共用接口。候选上盖局部修改只出现在评审派生文件中，R26基线不变。

数字检查已完成：81个按钮位置、91个解锁抽卡位置、105个指定随动位置及三槽总装配合；22种STL和4套3MF通过相关网格与单位检查。自由弹簧与挂钩的预压示意交叠单独说明。材料/喷嘴、自动选路、力、蠕变、寿命、开关通断和贴片尺寸仍待实物验证。仓库完整性检查不等于硬件验收。Git LFS仅配置本仓库，未推送；最终Fusion返回主页，无设计标签页。

## S01 follow-up / 条件切片与整理

The user authorized PLA / 0.4 mm preparation while the actual spool/nozzle remain unknown. Four P1S / PLA / 0.4 / Textured PEI conditional plates were sliced with official Bambu Studio 2.8.2.61; N3 print orientation and necessary supports were corrected. No printer was connected or started. Current instructions, full revision history, source map, test form and slice evidence are under [cad](../../cad/README.md), especially [S01](../../cad/prototypes/R29-integrable/slicing/S01-P1S-PLA-04/README.md). Digital output verification does not establish mechanical function. No electrical geometry or remote Git change.

用户授权先准备PLA／0.4条件版；真实料卷/喷嘴尚未知，另假设纹理PEI。用官方Bambu Studio完成四盘，修正N3打印方向并加必要支撑；未连接或启动打印机。完整历史、设计定位、测试表与切片证据统一存放cad，详见上述链接。数字核验不代表锁止实物成功；无电路或远程Git改动。
