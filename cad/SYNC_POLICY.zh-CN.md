# CAD 版本管理与 Fusion 审阅存储

[English](SYNC_POLICY.md) · [云端审阅索引](CLOUD_INDEX.zh-CN.md)

长期分支统一为 `cad/mechanical-design`。常规 Rxx/Axx 迭代都在该分支提交，通过 commit、模型文件名和设计历史记录版本。只有重大设计分歧才另开分支。旧本地名称 `cad/r29-integrable-prototypes` 已重命名；中断的推送没有创建旧名称的远端分支。新名称第一次成功推送包含 `926cc69` 及其历史和 575 个 Git LFS 对象，没有合并主分支。

Git 保存原生文件、生成源码、导出物、假设、核验依据与变更原因。现有私有 Fusion 项目 **AgentDock → CAD Review** 用于直接打开原生模型审阅。云存储不能替代 Git；仅本地 commit、尚未成功 push，也不算远端同步。

## 每个受控版本的必做步骤

1. 检查分支、工作区及上次记录的 Fusion 云端版本，保留无关改动。如果云端文件已有新的人工编辑，先打开并导出为新的本地版本，明确协调后再继续生成后续设计。
2. 仅打开当前需要的设计，将带版本名的 `.f3d` 或 `.f3z` 导出到 `cad/assemblies/…/native/` 或 `cad/prototypes/…/native/`，保留前版。中英文设计记录同步说明输入、改动与验证边界。
3. 在 `registry/cloud-sync-plan.json` 加入相对路径、SHA-256 和目标文件夹，通过 Fusion 标准脚本入口运行 `r29_cloud_sync`。已有内容及云端版本一致时复用；同名本地文件改变或云端版本改变时，必须协调，不自动覆盖。
4. 等待 Fusion 云端处理完成。在 `registry/fusion-cloud-map.json` 记录云端文件 ID、版本 ID/版本号、私有审阅链接和本地输入哈希。当前主要审阅版必须从云端重新打开，与本地原生文件比较几何摘要；核实模型可用，不能只记录上传请求。任何编辑先保存/导出，再关闭文档。
5. 更新云端索引和设计历史，重建并检查 CAD 清单，审阅暂存内容，只提交本轮 CAD/文档修改。依据本对话中用户对该长期 CAD 分支普通 push 的持续授权，核对 SSH 远端 `git@github.com:ziyanzeng/agentdock-hardware.git` 后，正常推送 `cad/mechanical-design`；不强推、不顺带合并主分支。
6. 核实远端 HEAD 等于目标提交。云端未处理完成和 Git 推送未完成必须分开报告，单边保存不能称为已同步。

## 文件夹与证据约定

- `01_Current_Assembly`：整机审阅候选；当前选择以 `registry/current-design.json` 为准。保留已存在的旧候选云文件；候选不等于制造放行。
- `02_R29_Prototypes`：N3 卡槽、B3 选择键总成，内部视图，打印排版和不同厚度弹簧。
- `90_History`：有名称的 R01–R28 历史模型、被否决的变体，以及早期 R30 候选。项目根目录原有云文件保持完整。
- 自动恢复、缓存和会话重复文件继续保存在 Git 的备份清单中，不混入日常云端审阅目录。首次同步计划涵盖 71 份有版本名称的原生文件，不等于全部恢复快照。

`r29_cloud_probe` 核查现有项目；`r29_cloud_sync` 依次上传原生文件，不保持模型文档打开；`r29_cloud_verify` 核验历史 A04/N3/B3；`r29_cloud_verify_current` 从当前注册记录选择整机核验。这些是主动执行的操作，不是后台自动同步服务。`DataFolder.uploadFile` 将原生档案导入 Fusion 云端，对应表记录确切输入哈希。云端再次导出的容器字节可能改变，所以重新打开时比较可见实体名称、包络、体积、实体和连通块摘要，不声称字节完全相同或完整拓扑等价。

云端链接继续受项目权限控制，不启用匿名或公开分享。审阅状态与打印实测验收保持分离。

## 单个文件只保留当前装配

每轮从 registry 指定的当前原生文件复制并重命名副本，再在原组件原处修改或替换；被替代几何从副本中移除，不能隐藏历代总装。只有显式登记的现用参考预留可以隐藏。使用 `revision_copy.py`；旧的追加并隐藏总装生成器已禁用。历史保存在独立文件、Git commit 和私有 Fusion。详见 [A35 整理记录](assemblies/R30-serviceable/REVISION_HYGIENE.zh-CN.md)。
