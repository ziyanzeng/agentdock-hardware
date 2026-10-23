# 检查证据

[English](../../validation/README.md) · [当前记录](../../validation/verification.json) · [v0.1.0](../../releases/v0.1.0/README.zh-CN.md)

根目录 LDO 工程用 KiCad 10.0.6 复检：**ERC 错误/警告 0，DRC 错误 0，未连线 0，一致性问题 0**；仍有 **两条用户已接受的 USB `silk_edge_clearance` 活动警告**，未通过排除隐藏。严格汇总 `hardware_checks_passed` 保持 false，`verify` 退出 1。板框、全部预期实体引脚及线宽检查通过，三个仅用于原理图的电源标记不计为实体封装。

Hall 探头 ERC/DRC/未连线/一致性全部为零；独立八焊盘、12×18 mm、双层及线宽检查通过。磁场和线束实测仍待完成。

[verification.json](../../validation/verification.json) 用 SHA-256 绑定设计、工具和结果。`source_commit` 表示父提交来源，哈希确定本次实际检查的字节。`python3 tools/hw.py status --json` 校验新鲜度。原生文件改后运行 `verify --record`、`docs`、`check`；仓库检查只证明一致性，不代表电气或实物验收。

当前预览：[易读主图](../../releases/v0.1.0/mainboard-readable.pdf)、[PCB 正面](../../releases/v0.1.0/pcb-front.svg)、[Hall 易读版](../../archive/proposals/hall-probe-readability/review/README.zh-CN.md)。validation 中旧 R1 PDF、布局调整记录及放置导出保留为历史，不可替代根目录 LDO 设计。[版本 manifest](../../releases/v0.1.0/manifest.json) 记录提升、易读图等价性及策略适配。

忽略的建议性 DRC 类别在报告中列出；零问题不能证明已测试被禁用类别。本版本不包含 Gerber/钻孔制造包、台架测试结果或制板批准。
