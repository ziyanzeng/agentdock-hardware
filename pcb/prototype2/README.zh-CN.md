# Prototype 2：统一主板与可替换语音副板

[English](README.md) · [电路审查](../../docs/prototype2/engineering.zh-CN.md) · [验证记录](../../validation/prototype2/README.zh-CN.md) · [BOM](../../bom/prototype2/README.zh-CN.md)

开发分支为 `hw/prototype2-modular-voice`，冻结基线 `460e6fa`。分别打开 mainboard、voice-a、voice-c、mic-a 目录内的 `.kicad_pro`，使用 KiCad 10.0.6。

| 工程 | 尺寸/层数 | 功能 |
|---|---|---|
| mainboard | 60 × 100 mm、四层 | 保留 LDO、MCU、USB-C、NFC、电机接口，新增 30 针副板口 |
| voice-a | 60 × 60 mm、四层 | 外接自锁按钮输入、共享控制/Hall 与数字麦克风接口 |
| voice-c | 60 × 100 mm、四层 | 相同主接口，另带 AGC 与四阶模拟滤波 |
| mic-a | 15 × 20 mm、双层 | 数字麦克风、底部声孔、去耦和阻尼 |

A/C 每次只装一种，断电替换。主板 J13 接副板 J1；A 的 J9 接载板 J1。见 [接口与测试约定](../../docs/prototype2/interface-and-validation.zh-CN.md)，上电前必须按同一导体核对两端 Pin 1 及全部逐针连通。

原生 CAD 是后续修改入口；初始化、摆放和标注脚本是阶段迁移工具，不能重新覆盖手工修改。需安装 KiCad 标准符号/封装/模型库；项目附带本地库和模型依赖哈希。STEP 与预览用于复核，不是打样文件。

`baseline.json` 保护旧板、发布与采购记录；每阶段已独立保存，回滚用新的 revert commit。保持本分支待复核，不自动合入 main。

四板检查：`python3 tools/hw.py verify --project prototype2 --record`。也可指定某块板；默认 prototype1 仍检查旧板。CAD 检查不代表采购、打样、固件或实物验收完成。

A 已缩为 60 × 60 mm；C 保留 60 × 100 mm。两者电气接口相同，安装孔不再全部重合。丝印：主板 v0.2.0，A v0.2.1a，C v0.2.1b；Team 17 / 20261022。见[外接按钮方案](../../docs/prototype2/enclosure-controls.zh-CN.md)。
