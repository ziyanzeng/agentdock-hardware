# v0.1.0：已选定的 LDO 设计基线

[English](README.md) · [主工程](../../pcb/agentslot_g431.kicad_pro) · [版本清单](manifest.json) · [当前检查](../../validation/verification.json) · [装配表](../../archive/legacy-bom/assembly-v0.1.0.zh-CN.md)

用户于 **2026-09-29** 确认此版本。将提交 `e58c9d9` 的最新 Option B LDO 提升到根目录 `pcb/`，PCB 和两份原理图的几何、网络及电气内容原样复制。保留 `agentslot_g431` 文件名以维持 KiCad 关联；版本记录于 VERSION、project.json 及本清单。

## 包含内容

- STM32G431RBT6、60×100 mm、四层铜、四角定位孔；共 117 个 PCB 封装，含四个仅在 PCB 上的安装孔。
- LDL1117S33R 3.3 V LDO、TPS259630 输入 eFuse、LM74700/Q1 防回灌、TPS2553 电机电源、TPS22918 NFC 电源、ESD/TVS 与 VBUS 检测。
- 三路外置电机接口、三路带 CS 控制 MISO 隔离的 NFC 接口、三个远端 Hall、复位、LED 及六个 4×4 mm 测试点。
- 通过 U9/C29 摆件及局部重布改善 USB，无蛇形线；D+/D− 主路径长度差 **0.041421 mm**。[详细证据](../../archive/proposals/power-options/option-b-ldo/review/usb-layout-improvement/README.zh-CN.md)
- 保留 USB-C 内部 Rd；NFC 复位为独立推挽 GPIO + 100 kΩ 弱下拉，正常工作为 HIGH。[制板前设计决定](../../archive/proposals/power-options/option-b-ldo/review/usb-layout-improvement/nfc-reset-decision.zh-CN.md)
- 主板紧凑审阅图与独立 Hall 紧凑审阅图。[主板 PDF](mainboard-readable.pdf) · [正面 PCB](pcb-front.svg) · [Hall PDF](../../archive/proposals/hall-probe-readability/review/hall_probe_readability_improvement.pdf)

## 检查及边界

从提升后的根目录工程重新执行原生检查，包含独立引脚意图、实际板框／线宽和 Hall 探头检查，见 [verification.json](../../validation/verification.json)。两条已接受的 USB 丝印板边警告继续显示，因此严格检查可能返回 1；仓库 CI 验证一致性，不证明硬件实测。

为适配根目录原有检查器，线宽记录增加逐段长度上限，并关闭隐式区域例外，只保留明确枚举的短线记录；仅改元数据，不改铜线、不放宽整片区域规则。旧 R1 报告／导出为历史资料，当前有效性以新哈希记录为准。

LDO 初始设计审阅限制为**持续 0.2 A**，仍需热验证。Mac 供电许可、三电机负载、启动／浪涌、准确线束／LED 采购、NFC 偏置与启动、受控阻抗叠层、机械适配仍待完成。版本确认不代表这些实测通过，也不代表制造批准。

## 恢复与后续工作

- 标签发布后可用 `git switch --detach v0.1.0` 取回该版本；修改前从它创建分支。
- 电源补全前的局部板可从 `r1-pre-power-tbd-20260928` 标签恢复。
- A/B 历史方案保留在 `proposals/power-options/`，后续主板修改进入 `pcb/`。
- 固件仓库继续预留；不包含 Gerber／钻孔输出、采购操作或实物验收。


另外审计并记录 34 条既有局部接地短线（0.15–3 mm）的实际几何例外，总数为 179；原 145 条未覆盖这些短线。公共接地铺铜未变，这是检查元数据补全，不是新增电流能力结论。三个原理图电源标记不计入实体焊盘预期。[审计](ground-escape-audit.json)
