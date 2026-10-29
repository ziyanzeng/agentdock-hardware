# R31 A09 FFC 选型

[English](FFC_SELECTION.md) · [逐针接线](WIRING.zh-CN.md) · [机器选型记录](ffc-selection.json)

用户于 2026-10-29 明确：两条 FFC 均未下单。保持现有 PCB 连接器位置和方向，选择下面两条现成线材，各 1 条；取代此前暂选的 203 mm 主板线和历史 Molex 候选。

| 用途 | 厂商料号／DigiKey 链接 | 所需数量 | 2026-10-29 页面单价／库存 |
|---|---|---:|---|
| 主板 J13 → Voice A J1 | [GCT 05-30-D-0152-A-4-06-4-G](https://www.digikey.com/en/products/detail/gct/05-30-D-0152-A-4-06-4-G/26775920)，30 芯，152 mm | 1 | $2.54／480 |
| Voice A J9 → MIC-A J1 | [GCT 05-10-D-0127-A-4-06-4-G](https://www.digikey.com/en/products/detail/gct/05-10-D-0127-A-4-06-4-G/26775865)，10 芯，127 mm | 1 | $1.51／387 |

DigiKey 订货号依次为 `2073-05-30-D-0152-A-4-06-4-G-ND` 和 `2073-05-10-D-0127-A-4-06-4-G-ND`。当时合计 $4.05，不含税运费；价格库存会变化。未执行下单。

两条均为 0.5 mm 间距、Type D 异面裸露触点、镀金端头；端部总厚度 0.30 ±0.03 mm、裸铜长度标称 4 mm、补强片标称 6 mm，符合现有 FH12 下接触连接器的 0.30 ±0.05 mm 厚度范围。料号长度后面的 A 指导体截面，不代表同面触点。[GCT B9 图纸](https://gct.co/files/drawings/gct-flat-flex-cable.pdf)、[Hirose FH12 资料](../../components/prototype2/datasheets/Hirose-FH12.pdf)。

按同号针脚连接，裸露导体朝向下方触点，两端平行插到底再闭合锁扣。不能因为芯数、长度相同就换成 Type A 同面线。补强端保持平直，避免拉扯锁扣。

## 路径与边界

A09 主板线采用五处圆柱面弯曲，设计半径 2 mm、外露平直端各 6 mm，按 16 mm 保守带宽核对。在原生 Fusion 中，141／143／147／151 mm 外露长度样本均无结构干涉；155 mm 样本撞左控制横梁，已拒绝。152 ±3 mm 总长在假设两端各插入 2–4 mm 时，对应 141–151 mm 外露长度。插入量是敏感性假设，尚非 FH12 实测尺寸；四个样本也不是连续公差范围的证明。[原生检查记录](../../cad/assemblies/R31-simple/evidence/H04/native-clearance.json)。

![临时 Fusion 走线视图；为看清线材隐藏底座](../../cad/assemblies/R31-simple/evidence/H04/main-route-147.png)

首轮 2 mm 网格包围盒过大，误报靠前壁的弯曲段。细化为最大 0.75 ×1 mm 网格，同时保留 0.175 mm 半厚度、0.1 mm 余量及曲率误差膨胀后，前壁误报消失。实际曲面最小 Y3.6 mm，前壁内面 Y2.4 mm；非相邻材料区域的膨胀包围盒也无自交。审阅网格是临时对象，A09 原生几何及 PCB 坐标未被改动。

MIC 沿用此前对 R31 结构核对过的 115／119／123／127 mm 外露路径样本；127 ±3 mm 总长、两端假设各插入 2–4 mm，对应 116–126 mm 外露。实际插接、弯折、保持力和音频信号仍待实测，不新增线夹或夹线架。

[GCT 规格书](https://gct.co/files/specs/gct-flat-flex-cables-spec_reva.pdF)给出这两个长度的总长公差 ±3 mm、每芯额定 0.5 A、最大导体电阻 2.2 Ω/m。其中 R0.5 mm 是折弯试验条件，不是通用最小弯曲半径许可，因此 R2 mm 安装仍需实物核对。两条无源线材不会新增主动电路负载；电流、触点压降和 I2S 表现仍需整机验证。本轮没有 prototype 或打印。
