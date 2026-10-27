# CAD 后续维护规则

[English](AGENTS.md)

- 长期使用 `cad/mechanical-design` 分支。普通迭代通过 commit 和带版本名的文件管理；只有重大设计分歧才建立另一个 CAD 分支，不按每个 Rxx/Axx 版本开分支。
- Fusion 原生文件、生成源码、导出物、核验记录和配对中英文设计说明均放在 `cad/` 下。
- 每个受控模型版本同时保存本地和现有私有 Fusion 项目 `AgentDock` 的 `CAD Review` 目录。在 `registry/fusion-cloud-map.json` 记录本地 SHA-256、云端文件 ID、云端版本和审阅 URL。排队上传不等于完成：确认 `isComplete` 并记录核验。
- 双端保存按 `SYNC_POLICY.md` 及中文版执行。覆盖或继续编辑前检查云端版本；本地和云端任一侧的用户编辑都要保留。
- 只打开当前需要的设计，导出/保存、核验后立即关闭。批量同步不能积累打开的设计文档。
- 用户在本对话中明确授权了 CAD 工作分支的普通 push，随后将同一分支更名为 `cad/mechanical-design`。推送前核对 SSH 目标；不因此授权强推、合并主分支、提交无关修改或公开分享 Fusion 文件。
- 恢复文件和被替代文件属于历史，不等于通过验收的制造版本。数字检查及 Git/云端同步不能代替物理验证。
