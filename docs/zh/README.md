# AgentDock 硬件仓库

R1 为 50 × 100 mm 四层审查版 PCB。已导入部分的原生 DRC 为 0 违规、0 未连接、0 原理图一致性问题。电源闭环和预留接口未完成，ERC 仍为 2 错误、13 警告；未进行实物验证或投板发布。

- [设计进度与待确认事项](STATUS.md)
- [BOM 表格](../../bom/BOM.zh-CN.xlsx)及 [CSV](../../bom/BOM.zh-CN.csv)
- [引脚分配与整机接口](interfaces.md)
- [装配与验证记录](assembly-validation.md)
- [元件来源与下载状态](component-index.md)
- [原理图 PDF](../../validation/agentslot_g431_schematic.pdf)、[PCB 布局 PDF](../../validation/PCB_LAYOUT_R1.pdf)、[R1 STEP](../../mechanical/agentslot_g431_R1_placement.step)

## 打开与更新

使用安装了标准库的 KiCad 10.0.6 打开 `agentslot_g431.kicad_pro`。保留现有 KiCad 文件名以保持原理图和 PCB 关联稳定。`fp-lib-table` 加载本地 `AgentDock.pretty` USB 封装；它只删除了原库 USB4085 的板外丝印，焊盘和引脚编号不变。完整 USB 订货料号仍待确认。

```text
agentdock-hardware/
  agentslot_g431.kicad_pro / .kicad_sch / .kicad_pcb
  ECE445_BOM_EN.xlsx / ECE445_BOM_ZH.xlsx
  BOM_EN.csv / BOM_ZH.csv
  DESIGN_PROGRESS_EN.md / DESIGN_PROGRESS_ZH.md
  PIN_ASSIGNMENT_PLAN_EN.md / PIN_ASSIGNMENT_PLAN_ZH.md
  ASSEMBLY_AND_VALIDATION_EN.md / ASSEMBLY_AND_VALIDATION_ZH.md
  AgentDock.pretty/       # project USB footprint
  components/            # original specification, PDFs, package CAD, manifests
  mechanical/            # current board STEP and future enclosure CAD
  reports/               # current ERC, DRC, PDF, netlist, hashes
  scripts/               # current design verification utility
```

根目录文档是主要入口，中英文同步维护。选型、采购、资料下载、原理图、布线及实物验证分别记录。修改 `components/bom_catalog.json` 时同步英文翻译及两份 BOM/CSV；不要重跑历史一次性生成器覆盖后续修改。KiCad 与外部文件工具交替编辑时，先关闭或重新载入旧窗口。

Git 忽略编辑器锁、本机偏好／历史、运行时链接、预览缓存、归档脚本和临时布线实验；正式检查记录、原始 PDF/DOCX、当前 STEP、BOM 与 KiCad 原生文件纳入版本追踪。原相邻 `components` 路径保留为本机兼容软链接，正式资料已集中到本仓库。

固件由独立 `agentdock-firmware` 仓库追踪，目前按要求保持空白；将来存放 STM32 工程、板级配置、电机/NFC/Hall 驱动、USB 固件及烧录调试文档。

私有仓库：[硬件](https://github.com/ziyanzeng/agentdock-hardware)、[固件](https://github.com/ziyanzeng/agentdock-firmware)。硬件已开始追踪 R1 审查版本，固件暂无提交内容。
