# 2026-09-29 — 限流、启动、储能与VBUS检测推算

[English](2026-09-29-power-chain-calculations.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-29**，America/Chicago（UTC−05:00）。日期依据：计算绑定2714c3b电源方案修订，说明9月29日器件设计；本条没有新增电路，也不声称实测。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Calculation / implemented component values / planned verification**（含义见月度索引）。

## 目标与依据

让两种稳压方案共有的保护电路在选型前可审阅。以下均来自设计说明／手册的筛查计算；公差、真实板热阻和模组电容仍需测试。

## 公式与实现决定

**式 PWR-3：输入限流。** R39=464Ω，一阶`0.6/(656µA/A×464)≈1.97A`；约1.75–2.20A包络不是板级保证范围。249k/100k与1.2V门限得UVLO4.188V，374k/100k得OVLO5.688V；220nF软启动按参考模型约24.9ms到5V。TPS259630锁断可能切掉MCU电源，固件未必能自行清故障。

**式 PWR-4：电机启动和储能。** TPS2553DBVR-1配26.1k，限流约0.908/0.989/1.081A，R41默认关。220µF±20%、10V电容最坏简算`264µF×5.5V/0.908A≈1.60ms`，小于5ms最短去毛刺时间。先保持相位关闭再开电源，初始等20ms。176µF承担0.2A、0.2ms缺口会跌约0.227V再加ESR；电容更大可能加剧浪涌，不能承担持续电机电流。

**式 PWR-5：NFC时序。** TPS22918配4.7nF，上升典型约8–9ms，初始等30ms供电稳定再复位；若模组总电容100µF、放电路径125Ω，则90→10%约`2.2RC=27.5ms`，实际电容未知。关电前信号需低或适当高阻，避免信号引脚回灌。

**式 PWR-6：存在检测。** 47k/150k分压比0.7614，5V时约3.81V进入可承受5.5V输入的SN74LVC1G17，输出3.3V数字信号给PA15/51脚；1nF时`τ≈35.8µs`。它检测受保护VBUS存在，不是ADC、CC许可或有保证的提前掉电预警。

## 完成、限制与下一步

两方案均画入这些值，并有USB／CC／Hall ESD和5V范围TVS。选LDO不证明启动、保护选择性、放电、热或USB许可通过。先在保护台式电源上验证电流／热及受控故障，再验证Mac与线缆；无充分许可时保持高负载关闭。

## 来源

- [Calculation derivations and manufacturer citations](https://github.com/ziyanzeng/agentdock-hardware/blob/2714c3b997100e738c30b433bf15a47e2f38d423/proposals/power-options/engineering.md).
- [Selected design explanation](../../docs/power-feasibility.md) — current navigation, not a new measurement.
