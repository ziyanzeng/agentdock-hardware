# 整板重排与外露引脚电源方案

[English](relayout.md) · [方案比较](README.zh-CN.md) · [计算](engineering.zh-CN.md) · [采购](procurement.zh-CN.md) · [精确快照](verification.json)

**两版 60 × 100 mm PCB 均已全部连通。** KiCad 10.0.6 检查均为 ERC 0、DRC 错误 0、未连接 0、原理图/PCB 不一致 0。仅保留此前你已允许忽略的两条 USB4085 丝印/板边警告，没有新增规则豁免。

分支：`modeling/two-power-options-leaded-protection-relayout`。根目录 `pcb/` 与 `64f5387` 逐字节一致；上一版方案可从 `5bac4c6` 恢复。基线元件编号与引脚网络保持不变，唯一沿用的变化为 U1.51 VBUS 检测；本次两案均大范围改变了元件位置。

## 布局

以下为 KiCad 绝对毫米坐标。板边 X=50–110，Y=50–150。

| 区域 | 当前布置及原因 |
|---|---|
| 四孔 | (55,55)、(105,55)、(55,145)、(105,145)，形成 50 × 90 mm 矩形，距板边 5 mm |
| MCU U1 | (80,80)，横向居中；局部去耦和引出线一同平移 |
| USB J2 | 外壳中心 X=80；封装原点为 (82.975,56.1)，旋转 180°，原点并非外壳中心 |
| 三路电机 | J3/J4/J5 的 pin 1 为 (106.5,85/106/127)，引脚中心距右边 3.5 mm；外侧逐行标 IN1–IN4、5V、GND |
| NFC | J6/J7/J8 靠左边，缓冲器及上拉仍按功能成组 |
| Hall | J9/J10/J11 在下边，附近为上拉、串联电阻、滤波和 ESD；远端传感器仍不放在主板上 |
| 电机下拉阵列 | R3–R14 为三行四列，X=80/84/88/92，Y=98/102/106 |
| 输入保护 | 右上方靠 USB，防回灌控制器/MOSFET 与 eFuse 分开成组 |
| 稳压与负载开关 | Buck/LDO 使用中下部空间；右侧电机开关及储能电容，左侧 NFC 开关 |
| 测试点 | 继续为 4 × 4 mm；TP5 移至 (76,112)，方便表笔并避开电机接口标注 |

A 共 122 个封装、新增 44；B 共 117、新增 39。[A 位置表](option-a-buck/placement.json)与[B 位置表](option-b-ldo/placement.json)可逐项检查。这次按完整 60 mm 板重排，四孔与外接接口一致，空隙用于装配和测试，不再保留原先右侧空扩展条。

## 电路和料号变化

- TPS259470 改 **TPS259630DDAR**，SOIC-8 侧面引脚可检查，**底部仍有必须焊接的隐藏散热焊盘**。增加 **LM74700QDBVTQ1 + AO3404A** 防回灌级；重算欠压/过压、限流电阻和软启动电容，不能只换封装。
- AP63203 改 **TPS62160DGKT**，DGK VSSOP-8 引脚外露、没有底部散热焊盘。满足同一 3.3 V 系统需求，**并非 pin-to-pin 替代**；电感改 2.2 µH，重做反馈和 C20 连接。
- 缺货的 TPD2E2U06DCKR 改 **TPD2E2U06DRLR** 外露引脚 SOT-553。信号 pin 3/5、GND pin 4、NC pin 1/2；封装固有焊盘边缘间距 0.15 mm，仅局部焊盘使用该间距，走线仍按 0.2 mm。
- 过时的 10 µF Murata 后缀改 **GRM31CR71C106KAC7L**，同为 1206/10 µF/16 V/X7R。新增阻容都有完整候选料号。

[计算文档](engineering.zh-CN.md)保留阈值、负载、散热及厂家出处。[采购表](procurement.zh-CN.md)列出新增的 30 种唯一 MPN、DigiKey 链接、价格和库存观察。部分页面为缓存；U13 页面带 Marketplace 标题需确认销售方，Q1 和 22 µF 电容为 NRND。没有下单或锁定库存。

## 布线与检查

通用电源主干 **1 mm**，MCU 区域供电分支 **0.5 mm**，数据 **0.25 mm**。细间距引脚不能直接接 1 mm：USB 电源短引出和 IC 焊盘颈部已按 UUID、线宽、长度和坐标写入 [A 线宽审计](option-a-buck/pcb/routing-policy.json)及[B 审计](option-b-ldo/pcb/routing-policy.json)。少数局部通道仍小于 1 mm，A 最长约 2.55 mm，需要复核电流密度，不能笼统声称所有电源线段都为 1 mm。

布线保留 MCU 局部已验证铜线，分信号/电源处理，再局部补线、重铺铜及原生检查。悬空末端已清理，每轮核对连通性。A 为接通一条 0.5 mm MCU 电源线，局部重布了 Hall3/NFC1 reset。最终检查覆盖全部电机、USB、Hall、NFC 网络。

沿用的 BOOT0 与 VBUS 检测短线仍经过 In1，每版合计 **10.920 mm**，是地层中明确记录的例外。地网络通过 DRC 连通检查，不等于高频回流路径完整；TA 仍需结合 USB 和开关电源回路复核。没有声称已完成板厂叠层或阻抗认证。

| 证据 | A | B |
|---|---|---|
| ERC | [0 项](option-a-buck/review/relayout/erc.json) | [0 项](option-b-ldo/review/relayout/erc.json) |
| DRC/一致性 | [0 错误、0 未连、0 不一致，2 条已接受警告](option-a-buck/review/relayout/drc.json) | [相同结果](option-b-ldo/review/relayout/drc.json) |
| 原生渲染 | [A](option-a-buck/review/relayout/pcb-render.png) | [B](option-b-ldo/review/relayout/pcb-render.png) |
| 视觉记录 | [A](option-a-buck/review/relayout/visual-review.json) | [B](option-b-ldo/review/relayout/visual-review.json) |

已检查当前原生 CLI 渲染图。computer use 打开 KiCad 时遇到 **Mac 锁屏**，所以 GUI 的 2D/3D 检查仍等待解锁，并与 CLI 检查分开记录。A 的 L1 尚无经过验证的厂家 3D 外形，模型缺失不能证明不会碰撞。旧 `review/*60*` 属于上一版布局。

## 剩余验收

- [ ] 解锁后完成原生 GUI 检查；独立核对 pin 1、方向、焊盘、钢网和散热过孔。
- [ ] TA 复核输入保护、防回灌、上电时序、局部细颈、USB/地回流和 Buck 高频/反馈。
- [ ] 实测 Mac 与线材的 USB-C 电流广播，固件取得取电许可后才开启负载。
- [ ] 测三电机同时运行、MCU/NFC/Hall 负载、热插拔/浪涌、短路、纹波和最高温升；B 仍受散热限制。
- [ ] 冻结基线 LED、连接器及线束型号，刷新库存，验证 NFC 电源与线束接口，复核 L1 焊盘和外形。
- [ ] 确认插拔空间、支柱、翻片保持力/卡位及启动回零。

这不是制板放行版本。`check_snapshot.py` 检查完整性；原生检查和视觉记录更新后才运行 `record_relayout.py`。旧 `record_snapshot.py` 针对上版固定位置，不能用于本分支。
