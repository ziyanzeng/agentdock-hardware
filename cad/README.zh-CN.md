# AgentDock CAD 管理

[English](README.md)

此目录统一管理 Fusion 原生设计及后续机械试件，位于本地分支 `cad/mechanical-design`。数字语音电路基于 `hw/v0.2.0-voice@03ce694` 及有记录的本地机械工作；本 CAD 分支不合并或放行电路改动。

| 用途 | 入口 |
|---|---|
| 设计细节与当前约束 | [设计定位表](DESIGN_MAP.zh-CN.md) |
| 变更原因与被否决方向 | [设计历史](DESIGN_HISTORY.zh-CN.md) |
| 当前条件试印包 | [S01](prototypes/R29-integrable/slicing/S01-P1S-PLA-04/README.zh-CN.md) |
| 当前整机评审 | [R30 A37 原生档案](assemblies/R30-serviceable/native/AgentDock_R30_A37_JoinedGuideCorners.f3d) |
| 当前独立试件 | [R29](prototypes/R29-integrable/) |
| 历史文件与哈希 | [原生文件台账](registry/legacy-native-files.json) |
| Fusion 已打开文档 | [会话盘点](registry/fusion-open-documents.json) |
| 当前建模入口 | [AgentDockCAD](tools/AgentDockCAD/AgentDockCAD.py) |
| 检测开关原厂图纸 | [NKK FB](references/NKK_FB.pdf) |

[Download print ZIP / 下载试印包](deliverables/AgentDock_R29_S01_P1S_PLA_04.zip)

R30 A37 为当前总装审阅候选，R26 保留为历史输入。R28 保留为历史试验，其中大尺寸按钮不再作为装机候选。R29 在规定数字检查及实物试验完成前均为实验状态，不能仅因文件已输出就认为设计通过。

原生 F3D/F3Z 按原字节保存，并记录来源和 SHA-256。[会话索引](archive/live-session-2026-10-26/index.html)逐份保存了清理时打开的153个完整文档，导出成功后才关闭，不按实体形状去重。后续5份工作文档同样保存关闭，索引共158份会话导出。[磁盘恢复台账](archive/2026-10-26-fusion-recovery/registry.json)另保留210份自动恢复文件及36份本机云缓存原生文件。它们是历史/恢复档案，不是获准设计版本。R26 和 R28 的 STEP 额外使用无损 `.step.gz` 保存，导入前解压；不重复存储所有历史 STEP，可从相应原生档案重新导出。原厂/公共参考文件保留原始来源和许可，标称几何不能当作已采购实物测量。

后续每次修订放入 `prototypes/Rxx-name/` 或 `assemblies/Rxx-name/`，包含 `native/`、`stl/`、`plates/`、`images/`、`evidence/` 及中英文说明。Fusion 导出的原生文件放进 native，保留前版；每个打印零件单独导出，说明单位、材料假设、装配、需购买件、约束、检查与待做实物试验。电气参考实体不进入打印盘，不把 G-code 当作通用交换格式。

修改完成后运行 `python3 cad/tools/catalog.py --write`，再运行 `python3 cad/tools/catalog.py --check`。仅暂存本次 CAD 与文档，检查暂存内容后本地提交。推送前仍须明确授权并核对 SSH remote。二进制 CAD 冲突须在 Fusion 中打开对比并作设计决定，不能文本合并。

在 Fusion“脚本和附加模块”注册 `tools/AgentDockCAD/`。`cad/operation.txt` 选择已定义操作，脚本在 Fusion 内创建新设计。目前旧 AgentDockR01 注册入口会把 r29_* 操作转发至此目录。lib 保留既有建模辅助函数，其历史入口不是当前工作流。交付为可编辑的原生 B-Rep 实体，尚非完整约束的参数化特征时间线。

## 会话与二进制管理规则

只打开当前需要的设计。导出原生文件到本目录并校验后关闭，下次需要再打开。R29脚本完成打印盘或只读检查后立即关闭自己的文档。r29_save_close逐份完整导出再关闭，失败或含外部链接的文档保留打开等待核查。

原生、STEP、网格和压缩档案使用本仓库的Git LFS，已在获授权的 CAD 分支同步到远端。克隆后需安装Git LFS并执行git lfs pull取得实际二进制，Git指针文本不是可打开的CAD。交付前运行git lfs fsck；文件清单记录实际工作区文件哈希，不是LFS指针哈希。推送仍须明确授权。

当前整机迭代：[R30 A37](assemblies/R30-serviceable/README.zh-CN.md) 采用短段无销燕尾拼缝、齐平的后盖侧支撑、简化翻页框架及底座前壁麦克风固定。它是尚未完成的工程候选，装配审查仍开放；独立原型条件试印继续使用 R29/S01。

双端保存规则：[Git + Fusion 同步流程](SYNC_POLICY.zh-CN.md) · [云端审阅索引](CLOUD_INDEX.zh-CN.md)。常规迭代始终使用同一个长期 CAD 分支。

独立新增 [P02 翻页底座接口试件](prototypes/P02-flip-mount/README.zh-CN.md)及[条件试印包](deliverables/AgentDock_P02_A37_P1S_PLA_04.zip)。P02 不替代 N3/B3；全框架朝向与 A37 导向角修复见[可打印性记录](assemblies/R30-serviceable/PRINTABILITY.zh-CN.md)。
