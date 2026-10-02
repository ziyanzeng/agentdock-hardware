# v0.1.0 LDO：一套整机的 DigiKey 下单清单

[English](DIGIKEY_ORDER.md) · [完整中文 BOM](BOM.zh-CN.xlsx) · [采购数据](procurement-v0.1.0.json) · [版本装配快照](assembly-v0.1.0.zh-CN.md)

**数量基准：1 块主板 + 3 块 Hall 探头，备件为 0。** 这是用户最后确认的一套用量；同型号的多个焊接位置已合并，不是“每个型号只买一颗”。电机、驱动板和 NFC 模组沿用已购库存。此文件是供你在 MyECE 手工下单使用的清单，没有提交订单。

依据 `main` 的 v0.1.0（`33f9a84`）原生文件核对了主板 113 个原理图封装位置和三个探头共 9 个位置。主板中 6 个是铜测试焊盘，3 个是 DNP；实际需装 104 个主板元件 + 9 个探头元件。PCB、原理图和已发布的装配快照保持原样；此 BOM 补全了通用封装的采购料号。

## 1. 本次应从 DigiKey 采购

以下是公开学校目录未能确认可领到的准确器件，包含特殊电阻、电容、贴片 LED 和已匹配的排针。小数量选择 **Cut Tape (CT)**；SOIC 缓冲器选择 Tube，排针选择 Bag。不要选整卷或带额外 $7 卷盘费的 Digi-Reel。

| 元件 / 规格 | 完整料号及下单链接 | 一套数量 | 位号 | 估价 USD |
|---|---|---:|---|---:|
| MISO 缓冲器，SOIC-14 | [SN74LVC125AD](https://www.digikey.com/en/products/detail/texas-instruments/SN74LVC125AD/377409) | **1** | main: U4 | $1.11 |
| 1×5、2.54mm 直排针 | [61300511121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300511121/4846831) | **1** | main: J1 | $0.25 |
| 3.3V LDO，SOT-223 | [LDL1117S33R](https://www.digikey.com/en/products/detail/stmicroelectronics/LDL1117S33R/7102071) | **1** | main: U6 | $0.41 |
| 电机限流开关，SOT-23-6 | [TPS2553DBVR-1](https://www.digikey.com/en/products/detail/texas-instruments/TPS2553DBVR-1/2047901) | **1** | main: U7 | $1.13 |
| NFC 电源开关，SOT-23-6 | [TPS22918DBVT](https://www.digikey.com/en/products/detail/texas-instruments/TPS22918DBVT/5979972) | **1** | main: U8 | $1.26 |
| 双路 ESD，SOT-553；必须是 DRL 封装 | [TPD2E2U06DRLR](https://www.digikey.com/en/products/detail/texas-instruments/TPD2E2U06DRLR/4878710) | **4** | main: U9, U10, U11, U12 | $3.96 |
| 6V TVS，SOD-123F | [SMF6.0A-T13](https://www.digikey.com/en/products/detail/littelfuse-inc/SMF6-0A-T13/5235578) | **1** | main: D5 | $0.53 |
| 220uF / 10V，直径 8mm 贴片铝电解 | [EEE-FK1A221P](https://www.digikey.com/en/products/detail/panasonic-industry/EEE-FK1A221P/766151) | **1** | main: C24 | $0.93 |
| 1×6、2.54mm 直排针 | [61300611121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300611121/4846833) | **3** | main: J3, J4, J5 | $0.99 |
| 1×8、2.54mm 直排针 | [61300811121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300811121/4846839) | **3** | main: J6, J7, J8 | $1.14 |
| 1×3、2.54mm 直排针 | [61300311121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300311121/4846825) | **6** | main: J9, J10, J11; probe1: J1; probe2: J1; probe3: J1 | $0.78 |
| 绿色 0805 贴片 LED | [LTST-C170KGKT](https://www.digikey.com/en/products/detail/liteon/LTST-C170KGKT/386776) | **4** | main: D1, D2, D3, D4 | $0.76 |
| eFuse，SO-PowerPAD-8 | [TPS259630DDAR](https://www.digikey.com/en/products/detail/texas-instruments/TPS259630DDAR/10445335) | **1** | main: U5 | $0.95 |
| 1×2、2.54mm 直排针 | [61300211121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300211121/4846823) | **1** | main: J12 | $0.13 |
| 249k、1%、1/8W、0805 | [RC0805FR-07249KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07249KL/727766) | **1** | main: R35 | $0.10 |
| 374k、1%、1/8W、0805 | [RC0805FR-07374KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07374KL/727893) | **1** | main: R37 | $0.10 |
| 464Ω、1%、1/8W、0805 | [RC0805FR-07464RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07464RL/727970) | **1** | main: R39 | $0.10 |
| 220nF / 25V X7R，0805 | [C0805C224K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C224K3RACTU/2212304) | **1** | main: C16 | $0.24 |
| 10uF / 16V X7R，1206 | [GRM31CR71C106KAC7L](https://www.digikey.com/en/products/detail/murata-electronics/GRM31CR71C106KAC7L/965995) | **2** | main: C19, C28 | $1.98 |
| 22uF / 16V X5R，1210 | [GRM32ER61C226KE20L](https://www.digikey.com/en/products/detail/murata-electronics/GRM32ER61C226KE20L/586553) | **1** | main: C21 | $1.88 |
| 26.1k、1%、1/8W、0805 | [RC0805FR-0726K1L](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0726K1L/727772) | **1** | main: R42 | $0.10 |
| 4.7nF / 50V C0G，0805 | [C0805C472J5GACTU](https://www.digikey.com/en/products/detail/kemet/C0805C472J5GACTU/2212835) | **1** | main: C26 | $0.80 |
| 施密特缓冲器，SOT-23-5 | [SN74LVC1G17DBVT](https://www.digikey.com/en/products/detail/texas-instruments/SN74LVC1G17DBVT/2255063) | **1** | main: U13 | $0.96 |
| 1nF / 50V C0G，0805（C30 必装） | [C0805C102J5GACTU](https://www.digikey.com/en/products/detail/kemet/C0805C102J5GACTU/411411) | **1** | main: C30 | $0.17 |
| 理想二极管控制器，SOT-23-6 | [LM74700QDBVTQ1](https://www.digikey.com/en/products/detail/texas-instruments/LM74700QDBVTQ1/9953058) | **1** | main: U14 | $2.58 |
| 30V N 沟道 MOSFET，SOT-23 | [AO3404A](https://www.digikey.com/en/products/detail/alpha-omega-semiconductor-inc/AO3404A/1855776) | **1** | main: Q1 | $0.50 |

**本表估计小计：$23.84**。

可导入采购工具的 [CSV 清单](DIGIKEY_ORDER.csv) 仅含上表，不自动包含学校缺货备选。

## 2. 学校核领：缺货才加到 DigiKey

[ECE Supply Center 目录](https://my.ece.illinois.edu/storeroom/catalog.asp) 有 `150103025 / SMT/SMD Resistors & Capacitors`，但未列各个值的封装、耐压及数量。因此不能把下面这些都标成“学校已确认有货”。带本表核领，匹配数值、精度、封装、介质及额定值；缺的按链接补单。特殊精密值及电源大电容已放上表以避免漏购，若学校能提供完全符合规格的实物，再由你删减订单。

| 元件 / 规格 | 完整料号及下单链接 | 一套数量 | 位号 | 估价 USD |
|---|---|---:|---|---:|
| 100nF / 25V X7R，0805 | [C0805C104K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C104K3RACTU/411167) | **16** | main: C1, C2, C3, C4, C5, C6, C7, C15, C11, C25, C29, C31, C32; probe1: C1; probe2: C1; probe3: C1 | $1.44 |
| 4.7uF / 25V X7R，0805 | [C0805C475J3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C475J3RACTU/12700961) | **1** | main: C8 | $1.09 |
| 1uF / 25V X7R，0805 | [C0805C105K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C105K3RACTU/3471727) | **6** | main: C9, C10, C17, C18, C23, C27 | $1.14 |
| 10k、1%、1/8W、0805 | [RC0805FR-0710KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0710KL/727535) | **6** | main: R1, R2, R15, R16, R17, R40 | $0.60 |
| 100k、1%、1/8W、0805 | [RC0805FR-07100KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100KL/730491) | **22** | main: R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R24, R25, R26, R27, R28, R29, R36, R38, R41, R43 | $0.79 |
| 4.7k、1%、1/8W、0805 | [RC0805FR-074K7L](https://www.digikey.com/en/products/detail/yageo/RC0805FR-074K7L/730876) | **3** | main: R18, R19, R20 | $0.30 |
| 220Ω、1%、1/8W、0805 | [RC0805FR-07220RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07220RL/727741) | **3** | main: R21, R22, R23 | $0.30 |
| 1k、1%、1/8W、0805 | [RC0805FR-071KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-071KL/730391) | **5** | main: R30, R31, R32, R33, R34 | $0.50 |
| 100Ω、1%、1/8W、0805 | [RC0805FR-07100RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100RL/727543) | **1** | main: R44 | $0.10 |
| 47k、1%、1/8W、0805 | [RC0805FR-0747KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0747KL/727973) | **1** | main: R45 | $0.10 |
| 150k、1%、1/8W、0805 | [RC0805FR-07150KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07150KL/727614) | **1** | main: R46 | $0.10 |

若本表全部需要购买，另加约 **$6.46**；两表合计约 **$30.30**。

另向学校领：

| 项目 | 数量 | 目录 / 来源证据 | 是否计入上方 DigiKey 小计 |
|---|---:|---|---|
| SW1：TL1105AF100Q | 1 | 240127100，目录 173 个，$0.51；领取待记录 | 否 |
| 板外面板 LED：HLMP3301 | 1 | 30150250，目录 318 个，$0.34；5mm 直插件 | 否 |
| J2：USB4085-GF-A | 1 | 用户此前确认学校渠道；公开目录未找到完整型号 | 否；领不到时[备选链接](https://www.digikey.com/en/products/detail/gct/USB4085-GF-A/9859662)，约 $0.91 |

学校有其他直插 LED，但不适配 D1–D4 的 0805 贴片封装。学校 6/8 针连接器只有候选目录项，尚未证明本体尺寸、朝向及孔型适配，因此上表保留匹配的 Würth 直排针。Hall 两端共需 **6 个 1×3 排针**，不是 3 个；它们无防呆结构。

## 3. 已购：本次不要重复下单

截图三张订单均显示 Purchased，接收栏为 0；这里把“已下单”和“到货”分开记录。电机数量来自用户本次明确说明。

| 元件 | 整机用量 | 已购数量 | 本次新增 | 订单 / 实付 |
|---|---:|---:|---:|---|
| STM32G431RBT6 | 1 | 2 | 0 | 262241 / $15.00 |
| 28BYJ-48 + 外置 ULN2003 驱动板 | 3 组 | 5 组 | 0 | 用户确认，沿用先前 $15 套装价 |
| HiLetgo RC522 模组 | 3 | 3（1 包） | 0 | 262249 / $9.99 |
| DRV5023AJELPGMQ1 Hall | 3 | 5 | 0 | 262243 / $2.46 |
| Radial Magnets 9098 磁铁 | 3 | 10 | 0 | 262243 / $3.32 |
| NUCLEO-G431KB 开发板 | 开发用，不装主板 | 1 | 0 | 262243 / $20.13 |

磁铁准确规格为直径 3mm、厚 2.5mm、径向充磁；旧 3×1.5mm 占位已修正。开发板是 **G431KB / Nucleo-32**，并非先前计划的 G431RB；主板仍使用已购的 G431RBT6。RC522 套装含 S50 卡/钥匙扣；NTAG215 的购买情况尚无证据，本次不自动加购。

## 4. 不要漏掉但不在本次 DigiKey 元件订单内

- 制板：主板 1 块（60×100mm、四层）+ 探头 3 块（12×18mm）；裸板、钢网另报价。采购清单不关闭既有制板前验证项。
- C12–C14：1nF DNP，共 3 个空位，买 **0**；**C30 的 1nF C0G 仍需买 1 颗**。
- TP1–TP6：PCB 自身裸铜焊盘，买 **0**；没有外部晶体、晶体负载电容、主板 ULN2003、Buck 或电感的采购项。
- 线束仍需三组电机、三组八线 NFC、三组三线 Hall，以及一组面板 LED 两线；板端排针已全数计入。电机板端六线需分接模块控制/电源，NFC 不能按针号直通。线端插壳、压接端子、额定线材、长度及应力释放尚未定型，不能冒充已采购的线束；见[接口表](../docs/zh/interfaces.md)。
- 四处 M3 螺丝/支柱长度取决于外壳，尚未定型；USB-C 数据线、SWD 调试器和自定义 1×5 调试线需使用实验室/已有设备并核对兼容性。NUCLEO-G431KB 不自动等于已备好外部主板调试器。

## 5. 选型与价格依据

2026-09-30 查询；DigiKey 页面可能是此前抓取的快照，不是实时购物车报价。上表每个料号链接同时是型号、库存和价格的来源。记录在 [procurement-v0.1.0.json](procurement-v0.1.0.json)；核对时各上表料号均有库存记录，结账时再次确认 CT/Tube/Bag、数量及价格。未包含税、运费、关税、学校费用和线束/机械材料。

- 已有电源料号保持 v0.1.0 一致。AO3404A、GRM32ER61C226KE20L 页面标 NRND 但有库存；本次原型沿用，不擅自改封装或参数。220uF 电容不同时间页面报价 $0.73/$0.93，估算取较新页面 $0.93。
- 新增采购匹配仅补全原有通用件：0805 LED 用 LTST-C170KGKT；通用 2.54mm 排针用 Würth 61300x11121。依据[原厂排针图纸](https://www.we-online.com/components/products/datasheet/61300611121.pdf)，间距 2.54mm、6mm 插接段、3mm 焊接段，额定每针 3A；推荐孔径 1.10±0.15mm 包含原图标称 1.00mm，制板公差仍需匹配。LED 阴极装在原封装 pad 1；见[Lite-On 资料镜像](https://www.ic-components.de/files/ab/LTST-C170KGKT.pdf)，原站下载返回拒绝访问。
- 100nF/1uF 统一采购 25V X7R；4.7uF 选择 25V X7R，满足原图 ≥10V。不能把电源 1206/1210 电容换成同值 0805。电容有效容量、温升、USB 供电及线束验证仍按既有发布检查进行。

填写 MyECE 时，先用第 1 表；第 2 表仅加入学校领不到的数量。你可自行增加备件。本清单没有为整数包装、折扣门槛或焊接损耗额外加量。

