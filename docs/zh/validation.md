# 验证证据

[English](../../validation/README.md) · [状态](STATUS.md) · [测试流程](assembly-validation.md)

## 当前机器记录

[verification.json](../../validation/verification.json) 将本次 KiCad ERC、DRC、几何检查绑定到输入哈希、工具版本、命令退出码和输出哈希。erc.json、drc.json、geometry.json 为对应原生/当前输出。`python3 tools/hw.py status --json` 只读检查时效，不重新运行 CAD。

**未进行实物测试。** 仓库一致性通过表示所述事实与文件一致，不代表电路完整。实际 ERC 问题存在时，原生验证仍返回失败。

## 适用范围与限制

- 仅覆盖已导入/已布线子集，J3–J8 逻辑连接器暂未进入 PCB。
- 电源保护、Hall、MISO 缓冲器和最终连接器尚未完成。
- 原项目中关闭的建议检查为：缺 courtyard、线端未位于过孔中心、调谐轮廓几何、符号封装过滤不匹配、封装类型与焊盘类型不匹配。本次迁移未新增单项排除。
- 未确立厂家叠层、USB 受控阻抗验收、载流验收或最终外壳适配。
- 原生设计文件只读验证；真实铜层修改后先有意填铜并保存。

## 审阅输出

[原理图 PDF](../../validation/agentslot_g431_schematic.pdf) · [PCB PDF](../../validation/PCB_LAYOUT_R1.pdf) · [PCB SVG](../../validation/pcb-preview.svg) · [网表](../../validation/agentslot_g431.net) · [引脚意图](../../validation/pin_net_intent.json) · [STEP](../../mechanical/agentslot_g431_R1_placement.step)

PDF/STEP/网表来自原生设计字节保持不变的 R1；SVG 是同一 PCB 的新导出。[迁移基线](../../validation/migration-baseline.json)保存原提交与设计哈希。它们用于审阅，不是 Gerber/钻孔制造输出。

## 历史记录

final_verification.json、drc_routed.json、erc_current.rpt、schematic_review.png 保留早期 R1 证据，其中旧路径对应迁移前结构。当前证据入口为 verification.json。

刷新时运行 `python3 tools/hw.py verify --record`、`python3 tools/hw.py docs`、`python3 tools/hw.py check`。真实台架结果按验证 Issue 表单和测试流程记录；不能因 CAD 检查而将实测标记为完成。
