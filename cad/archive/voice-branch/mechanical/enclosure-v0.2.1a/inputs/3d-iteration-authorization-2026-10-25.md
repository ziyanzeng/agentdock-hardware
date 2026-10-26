# R01 3D iteration authorization / 首轮三维迭代授权

The user has now explicitly authorized first-round 3D modeling in Fusion through Computer Use, superseding the prior 2D-only stage boundary for this iteration. Preserve the earlier requirements review as draft; do not label manufacturing acceptance.

Scope: preserve the accepted HTML; obtain CAD for every fitted BOM item and off-board component; import current PCB assemblies and component models into Fusion; build the complete initial AgentDock assembly for review. Match exact BOM types and MPNs. Record missing exact models and all approximations explicitly. No printing or procurement is authorized by this step.

用户已明确授权本轮进入 Fusion 三维建模并要求所有元件严格遵循 BOM。该新授权取代此前本阶段仅限二维的边界；需求草案和未实测尺寸仍保持对应状态。目标是完整首轮装配供审阅，并非制造验收。

## Fusion API fallback / Fusion API 后备方式

After repeated Computer Use canvas errors persisted after restart and user-confirmed unlock/foregrounding, the user explicitly replied: “允许使用 Fusion 内置 API”. The iteration may therefore use Fusion-native Python API for geometry and import operations, with UI inspection and save/export verification. This does not authorize substituting unidentified hardware models for exact BOM parts.

在重启及用户确认解锁并前置 Fusion 后，画布点击仍失败。用户明确回复“允许使用 Fusion 内置 API”，因此本轮允许使用 Fusion 原生 Python API 建模和导入，并通过界面检查、核验保存和导出。该授权不表示可将未知型号硬件模型冒充准确 BOM 部件。
