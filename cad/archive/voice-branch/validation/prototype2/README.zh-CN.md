# Prototype 2 CAD 交接

[English](README.md) · [原生工程](../../pcb/prototype2/README.zh-CN.md) · [验证套件 BOM](../../bom/prototype2/validation-kit.zh-CN.md) · [机器可读交接记录](handoff.json)

**CAD 与 BOM 已完成，实物验证待执行。** 所有变更保留在 `hw/v0.2.0-voice`，以 `460e6fa` 为基线，等待用户复核；不自动合入 main，不代表采购或打样放行。

## 检查结果与历史保护

四个工程分别通过 KiCad **10.0.6** 原生检查，启用全部 DRC 严重等级和原理图一致性检查。Prototype 2 不使用忽略类别或逐项排除。

| 工程 | ERC 错误／警告 | DRC 错误 | 已审查警告 | 未连接 | 原理图一致性问题 | 记录 |
|---|---:|---:|---:|---:|---:|---|
| 主板 | 0 / 0 | 0 | 3 | 0 | 0 | [记录](mainboard/evidence.json) |
| A | 0 / 0 | 0 | 0 | 0 | 0 | [记录](voice-a/evidence.json) |
| C | 0 / 0 | 0 | 1 | 0 | 0 | [记录](voice-c/evidence.json) |
| 麦克风载板 | 0 / 0 | 0 | 0 | 0 | 0 | [记录](mic-a/evidence.json) |

4 条警告继续显示：[逐项说明](warning-review.json) 绑定元件 UUID 和 PCB 哈希。3 条为同网走线与过孔的偏心铜重叠，间距和连通通过，强行移到中心会侵占邻网；另一条为带金属化散热孔的 SMD eFuse 封装分类提示。主板 U5 是 TPS259630，其裸露焊盘 9 接地；U6 才是 LDL1117，散热片接 3V3_LOGIC。

[独立审查](independent-audit.json) 的 **280 项**检查通过，覆盖 MCU 全部脚号、排线映射、A/C ID、Hall、LDO 隔离、ADC/滤波连接、未使用脚、原理图根路径和线宽；**46 个冻结基线文件哈希一致**。USB D+/D− 铜线几何完全保留。[布线审查](../../docs/prototype2/routing-review.zh-CN.md) 列出短颈例外和主板地层局部信号桥接，不把地层描述为无切割平面。Prototype 1 的 CAD、发布及采购历史保留，其独立检查仍如实记录旧板两条 USB 丝印警告。

## GUI 与可复核文件

已通过 computer use 打开四个工程的原理图、PCB 和 3D Viewer。[GUI 记录](gui-review.json) 说明检查对象与边界：主板 FFC 面向底部板外，模型中与附近器件无可见碰撞；A 为 60 × 60 mm、C 为 60 × 100 mm，电气接口相同、安装孔不同；J5/J6/J7 默认装配，板载自锁按钮已移除；三板新增 Team 17 / 对应版本 / 20261022 丝印（1 mm 粗体、0.25 mm 笔画）；麦克风载板具有底部声孔与最大尺寸包络模型。封装脚号和尺寸另按[器件资料](../../components/prototype2/README.zh-CN.md)核对。

| 板 | 原理图 | 拟装元件 STEP | 顶面预览 |
|---|---|---|---|
| 主板 | [PDF](review/mainboard/schematic.pdf) | [STEP](review/mainboard/mainboard.step.gz) | [PNG](review/mainboard/top.png) |
| A | [PDF](review/voice-a/schematic.pdf) | [STEP](review/voice-a/voice-a.step.gz) | [PNG](review/voice-a/top.png) |
| C | [PDF](review/voice-c/schematic.pdf) | [STEP](review/voice-c/voice-c.step.gz) | [PNG](review/voice-c/top.png) |
| 麦克风载板 | [PDF](review/mic-a/schematic.pdf) | [STEP](review/mic-a/mic-a.step.gz) | [PNG](review/mic-a/top.png) |

STEP 不含 DNP；渲染预览可能显示 DNP 模型，装配以 BOM 为准。这些 CLI 导出物是复核材料，不是 GUI 截图或制造文件。[导出哈希](review/manifest.json) 绑定实际源文件。KiCad 通用模型仅为封装示意，官方 STEP 与明确标注的尺寸包络另行保存。按钮帽/面板、锁扣行程、排线弯折和麦克风声道仍需在外壳设计中验证。

## 电气与采购结论

- 保留 STM32G431RBT6、LDL1117。A 使用 I²S2/DMA，C 使用 ADC2/DMA；本轮只规定传输与电脑转录接口，没有实现固件。
- 5 V 输入下新增功耗预算估算为 A **0.335 W**、C **0.375 W**，预留 **0.4 W／80 mA**。录音时保留电机保持电流。整机功率结论依赖主 3.3 V 实际负载满足 0.2 A 热评估检查线，以及 USB-C 源明确允许足够电流；完整模式按已确认 3 A 公告的源设计。这些不是实测功耗。
- 模拟滤波标称 −3 dB 为约 **6.78 kHz**，24 kHz 处衰减 **44.07 dB**。时钟、容差、DMA、USB、热和限流假设见[电气核算](../../docs/prototype2/engineering.zh-CN.md)与[计算数据](calculations.json)。
- 32 个新 CAD 型号已有准确后缀、封装及 MOQ1 小批量 DigiKey 采购记录；库存尚未保留。缺货 ADR 包装改为 SN74LVC14ADT；TPS7A2433 输出采用已审核的 2.2 µF 电容。选定的 Murata 1 µF 可采购但为 NRND。资料下载失败和非厂商模型均保留标记。
- Prototype 1 下单量不等于收货或可分配库存。学校部分仍全未领取，在学校找。套件表是毛需求，采购前核对实际余料与分配。槽位接线口 J5/J6/J7 默认装配；J8 远程录音口和 AGC 禁用支路仍为 DNP 选项。

## 复现与后续

```sh
python3 tools/hw.py verify --project prototype2 --record
python3 tools/prototype2/bom.py
"/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3.9" tools/prototype2/audit.py
python3 tools/prototype2/export_review.py
python3 tools/prototype2/handoff.py
python3 tools/hw.py check
```

原生检查可指定 `--project mainboard`、`voice-a`、`voice-c` 或 `mic-a`。`handoff.py` 会拒绝过期的检查、BOM、独立审查、已归档下载和导出哈希。生成/迁移脚本不能覆盖后续手工编辑；继续用新 commit 保存，回滚用 revert，不改写历史。

按[接口和实物测试步骤](../../docs/prototype2/interface-and-validation.zh-CN.md)执行断电替换、FFC 逐针通断、七种槽位组合、目标冲突锁存、60 秒无丢帧、30/50/80 cm 收音、模拟增益/频响/削顶、三电机保持＋录音功耗、热稳态和关断回灌。实物结果均待填写。用户复核通过后才能讨论合并；固件、采购、打样继续分别处理。

本次缩板前原生文件已保存在 [02fcd8a 快照](../../archive/revisions/prototype2/02fcd8a-before-compact-a/README.md)。[6–10 mm 外壳按钮方案](../../docs/prototype2/enclosure-controls.zh-CN.md)采用打印自锁机构加常开触点检测；机械机构、最终线束和实物验证仍待完成。
