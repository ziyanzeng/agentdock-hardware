# R31 驱动、功耗与接口依据

[English](ENGINEERING.md)

白色指示灯选用 **ROHM SMLMN2WB1CW1**，两端子 0805 贴片 LED，本体标称 2.0 ×1.25 ×0.8 mm，不是另带电源的灯光模块。[DigiKey 商品页](https://www.digikey.com/en/products/detail/rohm-semiconductor/SMLMN2WB1CW1/9090456)，剪带料号 `846-SMLMN2WB1CW1CT-ND`；价格仍未知，下单时核对库存。[ROHM 官方产品页](https://www.rohm.com/products/led/chip-leds-mono-color-type/automotive/smlmn2wb1cw-product)。随包数据手册给出 5 mA 下 Vf 为 2.5 /2.9 /3.4 V；5 mA 光强分档不能保证亚毫安亮度。

## 驱动和新增负载

每路为 5V_PROTECTED →3.3 kΩ ±1% →LED →AO3400A 漏极，源极接地；栅极串 1 kΩ，并加 100 kΩ 下拉。逻辑输出只驱动 MOSFET 栅极，不承担 LED 电流，因此不依赖 3.3 V 输出能覆盖白光 LED 最大压降。

[AO3400A 手册](https://www.aosmd.com/sites/default/files/res/datasheets/AO3400A.pdf)规定 VGS=2.5 V 时导通电阻最大 48 mΩ。TCA9539 在 VCC=3.0 V、IOH=−8 mA 时保证 VOH≥2.6 V。每路新增栅极直流负载约 33 µA，计入 Voice A 原有 100 kΩ 下拉后约 66 µA。以 2.6 V 起算并考虑 1% 电阻误差，面板栅极仍≥2.574 V。电源灯多经过 R33，与面板串联栅极电阻合计两颗，3.0 V 逻辑电源时也高于 2.5 V。选型依据是规定的导通电阻条件，不只是阈值电压。[AO3400A DigiKey 页](https://www.digikey.com/en/products/detail/alpha-omega-semiconductor-inc/AO3400A/1855772)。

| 计算 | 结果 |
|---|---:|
| 单灯标称：(5.0−2.9) V /3.3 kΩ | 0.636 mA |
| 五灯标称 | 3.18 mA |
| 保守筛算：五灯、6 V、Vf=0、电阻−1% | 9.183 mA |
| 新增栅极／下拉余量 | <0.35 mA |
| 保守新增供电电流 | <10 mA |
| 上述筛算中单颗 LED 电阻最大耗散 | 11.1 mW |

6 V 是刻意保守的计算假设，不代表输入保护保证将瞬态钳位到 6 V。以 Vf=0 求电流上界，避免将 5 mA 下压降下限错误外推到亚毫安。五路按同时亮起计，没有减去移除原四颗内部 LED 所节省的电流。

Prototype 2 规定扩展部分保留 **5 V、80 mA**。A 路规划为控制 25 mA＋MCU／传输增量 40 mA＋音频 2 mA＝67 mA；加入 <10 mA 后 **<77 mA**，小于 80 mA。余量较小且只是规划，不是实测。LED 从受保护 5 V 取电，3.3 V 仅增加小量栅极负载。整机电机／NFC 及固件负载约束仍有效；此前含余量 1.913 A 的估计未通过主限流器 1.749 A 筛算下界，本轮没有解决那个独立的整机假设。

预算来源为源提交 `03ce694616a7f1f797079bf53010b97a1a297e06` 的 `docs/prototype2/engineering.md` 扩展功率／限流章节。可移植摘录附在 `validation/prototype2-power-budget-excerpt.txt`，记录源路径及提交。厂家数据手册位于原生源码包 `components/prototype2/datasheets/`。

## 控制与装配影响

四个 TL2201EEYA 双刀双掷自锁按钮各使用一刀，按厂家接点和 2.50 ±0.38 mm 操作行程设计，取代定制打印锁止／凸轮。保留四路原有 10 kΩ 上拉、1 kΩ 输入串联电阻、1 µF 电容及施密特输入。固件至少确认 20 ms 稳定电平；硬件滤波本身不能证明按键无抖动。

三路独立选择器保留多选能力，第四路为自锁录音控制。上电时按钮已锁定不能自动开始录音。录音期间冻结目标，改变选择沿用确认流程。REC 灯反映真实录音状态，不直接复制开关电平；LED 引脚改为输出前先把输出锁存器设低。硬接电源灯只表示逻辑电源存在，不表示 ASM／主机已准备好。本次 PCB 工作不包含固件实现或实体行为验收。

面板连接器统一采用 [Würth 61300511121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300511121/4846831)，1×5、间距 2.54 mm，线束按编号对应。两处 FFC 保留原封装、旋转、坐标及电气含义；实际线缆接触面、长度／弯折空间与导通仍待实物集成检查，本轮不为这些假设移动或重排 FFC。

## 证据边界

随包保留原生哈希、CLI 原始报告、GUI 报告、网表逐脚对照及 Gerber／三维检查。CLI 的 4／9 条一致性警告只对应明确悬空脚，原样呈现。KiCad 10.0.6 的 CLI／GUI 有不同原理图加载路径，但这里没有认定具体上游缺陷，也没有增加豁免来得到通过结果。

后续 CAD 使用已保存的 STEP／原生接口。面板是 30 mm 方板，两处 2.7 mm 非金属化孔局部坐标为 (3,15)/(27,15) mm，按钮中心 (15,10) mm，LED 为 (9,23)/(21,23) mm，背面排针行 y=27 mm。保留下方线束空间，用平直支撑承受按压力，避免让重复按压力只靠胶或焊点承担。采用简单定位、平板支撑及直柱横梁，本包不发布新 prototype。
