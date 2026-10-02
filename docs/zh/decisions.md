# 当前设计决定

[English](../decisions.md) · [时间线与证据](../../notebooks/tom/README.zh-CN.md) · [接口](interfaces.md)

| 当前采用 | 原因 / 限制 | 详情 |
|---|---|---|
| LDO v0.1.0，60×100 mm 四层板 | 2026-09-29 选定；原生完整性不代表热验证通过 | [电源](power-feasibility.md) |
| STM32G431RBT6、原生 USB、HSI48/CRS 计划 | 12 路电机相位 GPIO 加读卡器、传感器和调试信号；时钟固件未验证 | [接口](interfaces.md) |
| USB4085-GF-A，作业标准封装 | 用户确认学校渠道；实收后缀/版本仍需检查 | [USB](usb.md) |
| 内部 UCPD Rd，CC1/CC2 分开 | 并非悬空；不能未经重新审阅再并联外部 Rd | [USB](usb.md) |
| 三块外置 ULN2003AN 板与每路 1×6 排针 | 对应实物照片；PC0–PC11 控制相位 | [电机线束](motor-interface.md) |
| 三块外置 HiLetgo RC522，CS 控制 SN74LVC125AD | 各自复位/IRQ/CS，共享 SPI，不靠复位隔离 MISO | [NFC 复位](nfc-reset.md) |
| 100 kΩ 弱下拉，推挽 HIGH 运行 | 下拉不会强制 GPIO 为 LOW；模组内部偏置尚未测量 | [复位推算](nfc-reset.md) |
| 三个 DRV5023 远端探头，回零后计步 | 一颗磁铁只提供基准，不是绝对页位反馈 | [远端传感器](remote-sensors.md) |
| 六个 4×4 mm 测试焊盘、四个 0805 LED | 无需购买独立测试针；采购匹配 LTST-C170KGKT | [BOM](bom.md) |
| 一主板加三探头，不自动添加备件 | 最新数量要求；已购件不重复采购 | [下单清单](../../bom/DIGIKEY_ORDER.zh-CN.md) |

备选方案和推理变化放入带日期的 Notebook。新决定同步更新当前接口、BOM 和验证文档。没有测量记录的实物测试保持待完成。

历史依据：[power / 电源](../../notebooks/tom/2026-09-29-power-options-and-60mm-routing.zh-CN.md) · [USB / CC / NFC](../../notebooks/tom/2026-09-29-ta-usb-cc-nfc-review.zh-CN.md) · [Hall / home](../../notebooks/tom/2026-09-28-remote-hall-and-nfc.zh-CN.md) · [v0.1.0](../../notebooks/tom/2026-09-29-ldo-v010-selection.zh-CN.md)
