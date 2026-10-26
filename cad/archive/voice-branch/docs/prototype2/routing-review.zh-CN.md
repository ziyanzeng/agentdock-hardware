# 布线与剩余警告复核

[English](routing-review.md) · [中文](routing-review.zh-CN.md)

信号 0.25 mm、3.3 V 逻辑/MCU 与局部音频电源 0.5 mm、5 V 主干 1.0 mm。保持原板 0.2 mm 制造最小线宽；C 的 MAX9814 短引出使用 0.2 mm，未放宽制造规则。

逐条窄线段记录在 [独立审查 JSON](../../validation/prototype2/independent-audit.json) 的 width_exceptions 中。它们是焊盘短颈或小电流检测/指示支路，不能推广为整段电源主干宽度。

| Board | Bounded segments | Maximum single length (mm) |
|---|---:|---:|
| mainboard | 34 | 1.4250 |
| voice-a | 12 | 1.1000 |
| voice-c | 31 | 2.4360 |
| mic-a | 4 | 1.4156 |

主板第二层保留 GND，但 MCU 周围使用以下信号桥接。不能将它描述为整片无切割地平面。原生填铜后 GND 有两个几何区域，通过已有地铜/过孔保持电气连通；原生 DRC 无 GND 未连接。A/C 的 GND 填铜各一个区域，载板底层一个区域。后续实物仍需验证音频噪声与 USB 传输。

| Net on main GND layer | Total length (mm) |
|---|---:|
| /HALL2_RESERVED | 5.955 |
| /I2S_BCLK_MCU | 13.191 |
| /M1_IN1 | 7.660 |
| /M3_IN1 | 6.250 |
| /M3_IN3 | 5.908 |
| /NFC2_CS_N | 35.116 |
| /NFC3_IRQ_N | 4.587 |
| /NRST | 4.778 |
| /SPI1_MISO | 7.749 |

USB D+/D− track/via geometry is exactly preserved from the frozen LDL1117 baseline. Minimum projected copper-edge distance from the listed layer-2 signal bridges to USB data traces is 0.425 mm; the 0.2 mm signal-to-GND fill clearance does not cut directly under those USB traces. Raw summed conductor lengths include connector branches and are not a differential electrical-delay measurement.

所有原先默认关闭的五类可选 DRC 提示在新工程中均已打开，没有排除项。剩余 4 项警告逐条记录在 [warning-review.json](../../validation/prototype2/warning-review.json)，与 PCB 哈希绑定：主板两个过孔旁接、C 一个过孔旁接均有真实铜重叠且通过间距/连通检查；强行对中心会侵占邻网空间。另一项是主板 U5 TPS259630DDAR eFuse 的 SMD 接地裸露焊盘 9 内置金属化散热孔，触发“应为通孔器件”的启发式提示；实际仍按 SMD 装配。警告继续可见，没有隐藏规则。

USB4085 使用本地保留封装：所有焊盘与标准库一致，保留原板边缘截短丝印与 0.15 mm 局部间距。排针 J7 附近多余 SPI 过孔已改用排针金属化孔换层，消除孔距警告。
