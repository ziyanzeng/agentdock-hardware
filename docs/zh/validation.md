# 验证证据

[English](../../validation/README.md) · [状态](STATUS.md) · [测试流程](assembly-validation.md)

## 当前机器记录

[verification.json](../../validation/verification.json) 将本次 KiCad ERC、DRC、几何检查绑定到输入哈希、工具版本、命令退出码和输出哈希。erc.json、drc.json、geometry.json 为对应原生/当前输出。`python3 tools/hw.py status --json` 只读检查时效，不重新运行 CAD。

**未进行实物测试。** 仓库一致性通过表示所述事实与文件一致，不代表电路完整。实际 ERC 问题存在时，原生验证仍返回失败。

## 适用范围与限制

- 主板包含全部原理图封装及四个机械孔；J3–J12均已进入PCB，没有排除逻辑接口。
- NFC、Hall和简单外围已画；电源保护和准确配对连接器选型待完成。
- 原项目中关闭的建议检查为：缺 courtyard、线端未位于过孔中心、调谐轮廓几何、符号封装过滤不匹配、封装类型与焊盘类型不匹配。2026-09-28 按用户明确要求，逐项排除两条 USB 板边丝印警告并在工程中保留注释；其他类别保持原设置。
- 未确立厂家叠层、USB 受控阻抗验收、载流验收或最终外壳适配。
- 原生设计文件只读验证；真实铜层修改后先有意填铜并保存。

## 审阅输出

[原理图 PDF](../../validation/agentslot_g431_schematic.pdf) · [PCB PDF](../../validation/PCB_LAYOUT_R1.pdf) · [PCB SVG](../../validation/pcb-preview.svg) · [网表](../../validation/agentslot_g431.net) · [引脚意图](../../validation/pin_net_intent.json) · [STEP](../../mechanical/agentslot_g431_R1_placement.step)

PDF/STEP/网表/SVG 已针对 2026-09-28 NFC、Hall及简单外围版本重新生成。[迁移基线](../../validation/migration-baseline.json)保存原提交与设计哈希。它们用于审阅，不是 Gerber/钻孔制造输出。

## 历史记录

final_verification.json、drc_routed.json、erc_current.rpt、schematic_review.png 保留早期 R1 证据，其中旧路径对应迁移前结构。当前证据入口为 verification.json。

刷新时运行 `python3 tools/hw.py verify --record`、`python3 tools/hw.py docs`、`python3 tools/hw.py check`。真实台架结果按验证 Issue 表单和测试流程记录；不能因 CAD 检查而将实测标记为完成。

当前 DRC：未修改标准 USB4085 外形在板边产生两条 `silk_edge_clearance` 警告；DRC 错误、未连接及一致性问题均为零，这两条已按用户指示逐项忽略并保存注释，全局规则仍启用；当前活动 DRC 问题为零。


## 独立 Hall 探头

同一验证命令检查探头，结果写入[verification.json](../../validation/verification.json)的 `hall_probe` 字段。原生[ERC](../../validation/hall_probe_erc.json)、[DRC/一致性](../../validation/hall_probe_drc.json)、[引脚/线宽/板框](../../validation/hall_probe_geometry.json)、[原理图PDF](../../validation/hall_probe_schematic.pdf)、[布局PDF](../../validation/hall_probe_layout.pdf)和[STEP](../../mechanical/hall_probe_placement.step)覆盖12×18mm双层候选小板。电源标志表示外部供电；磁性、线缆和支架仍待实测。

[布局调整记录](../../validation/layout-refinement.json)包含本轮0805/中央摆件调整、铜段/过孔/总线长取舍、三处规划预留及原生GUI截图哈希；[原铜线审计](../../validation/existing-copper-preservation.json)记录授权修改和47个保留USB项目。
