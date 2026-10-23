# AgentDock Hardware — v0.2.0 语音版

[English](../../README.md) · [状态](STATUS.md) · [BOM](../../bom/README.md) · [设计记录](../../notebooks/tom/README.zh-CN.md)

**此分支维护模块化麦克风版本：PCB 尚未到手，正在准备元件订单。** 已收到、正在焊接的 v0.1.0 LDO 板保持在 [main](https://github.com/ziyanzeng/agentdock-hardware/tree/main)。两版均未完成实物验收。

| 当前版本 | GitHub 分支 | 当前工作 | 元件 |
|---|---|---|---|
| v0.1.0 LDO | [main](https://github.com/ziyanzeng/agentdock-hardware/tree/main) | 已收裸板，正在焊接 | [BOM](../../bom/v0.1.0/README.zh-CN.md) · [Excel](../../bom/v0.1.0/BOM.xlsx) |
| v0.2.0 语音 | [hw/v0.2.0-voice](https://github.com/ziyanzeng/agentdock-hardware/tree/hw/v0.2.0-voice) | 新元件备料，等待 PCB | [BOM](../../bom/v0.2.0/README.zh-CN.md) · [Excel](../../bom/v0.2.0/BOM.xlsx) |

AgentDock 将三个 NFC 槽位与软件项目状态及电机显示关联。新版加入共用语音输入和外置机械自锁槽位控制，一根 USB-C 连电脑，电脑保存录音并转录/播报。固件另行实现。

<!-- status:start -->
**v0.2.0：CAD 与 BOM 已完成，PCB 未收，正在备料；实物验证待执行。**

[CAD checks](../../validation/prototype2/README.md) · [BOM](../../bom/v0.2.0/README.md)

<!-- status:end -->

## 打开当前设计

| 板子 | 尺寸 / 层数 | 功能 | KiCad |
|---|---|---|---|
| 主板 v0.2.0 | 60×100 mm / 4 | LDL1117、G431、USB、NFC、电机、30 针接口 | [工程](../../pcb/prototype2/mainboard/mainboard.kicad_pro) |
| A v0.2.1a | 60×60 mm / 4 | I²S 音频接口、控制和 Hall 接口 | [工程](../../pcb/prototype2/voice-a/voice-a.kicad_pro) |
| C v0.2.1b | 60×100 mm / 4 | MAX9814＋TLV9062 模拟前端、控制和 Hall 接口 | [工程](../../pcb/prototype2/voice-c/voice-c.kicad_pro) |
| MIC-A | 15×20 mm / 2 | DMM-4026-B-I2S-R 底部声孔麦克风，只接 A | [工程](../../pcb/prototype2/mic-a/mic-a.kicad_pro) |

```text
A：电脑 — USB-C — 主板 — 30针排线 — A — 10针排线 — MIC-A
C：电脑 — USB-C — 主板 — 30针排线 — C — 屏蔽线 — 模拟麦克风
```

A/C 断电替换，运行时只装一种。三个外置打印锁扣经 J5/J6/J7 接回副板，目标行程 6–10 mm，检测触点和机构仍需机械复核。共用录音/停止按钮控制采集；录音中变更槽位必须确认后才提交。

## 备料与装配入口

| 任务 | 文件 |
|---|---|
| 按实板丝印找元件 | [v0.2.0 BOM](../../bom/v0.2.0/README.zh-CN.md)，先筛板名再查位号 |
| 核对采购量 | [验证套件需求](../../bom/prototype2/validation-kit.zh-CN.md)，不自动占用 P1 库存 |
| 电路、电源及测试 | [工程审查](../prototype2/engineering.zh-CN.md)、[接口和测试约定](../prototype2/interface-and-validation.zh-CN.md) |
| 器件资料和封装 | [器件索引](../../components/prototype2/README.zh-CN.md) |
| 布局和检查证据 | [CAD 索引](../../pcb/prototype2/README.zh-CN.md)、[原生检查与预览](../../validation/prototype2/README.zh-CN.md) |
| 外壳按钮 | [机构研究](../prototype2/enclosure-controls.zh-CN.md) |
| 上次制造导出 | [提交记录](../../submissions/2026-10-22_Prototype2_TA/README.md) |
| 最终 report | [设计过程、取舍和整理记录](../../notebooks/tom/2026-10-23-design-evolution-and-repository-cleanup.zh-CN.md) |

## 开始工作

使用 KiCad 10.0.6 及工程自带库，先打开目标板对应工程。

```bash
git clone git@github.com:ziyanzeng/agentdock-hardware.git
cd agentdock-hardware
git switch hw/v0.2.0-voice
python3 tools/hw.py check
python3 tools/bom_versions.py --check
python3 -m unittest discover -s tools/tests
```

原生检查：`python3 tools/hw.py verify --project prototype2`。检查不能替代实物验证，详见 [工具说明](tools.md)。

## 历史资料

[archive](../../archive/README.md) 保留旧电源/语音提案和过时 BOM；[Tom 的 notebook](../../notebooks/tom/README.zh-CN.md) 持续维护。[v0.1.0 发布记录](../../releases/v0.1.0/README.zh-CN.md) 和制造提交包保留。此分支现行 CAD 为 `pcb/prototype2/`，main 现行为 `pcb/`；本次不把 P2 合入 main。
