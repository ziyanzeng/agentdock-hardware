# Prototype 2 BOM 与采购准备

**当前装配入口：[按实际丝印查找的 v0.2.0 BOM / Excel](../v0.2.0/README.zh-CN.md)。下列分板导出保留设计阶段的来源记录。**

[English](README.md) · [验证套件](validation-kit.zh-CN.md) · [供应记录](procurement.json) · [封装资料审查](../../components/prototype2/package-review.json)

分别提供 [主板](mainboard.zh-CN.md)、[A](voice-a.zh-CN.md)、[C](voice-c.zh-CN.md)、[麦克风载板](mic-a.zh-CN.md) 的原生 CAD BOM。JSON 保留“板名＋位号”稳定 ID、装配/DNP、精确 MPN、来源及旧采购状态。运行 `python3 tools/prototype2/bom.py` 会同时检查原理图和 PCB 的值、封装、DNP 一致。

验证套件为四板各一块，共用一条 30 针线，另配 10 针短线和 C 的模拟麦克风。三颗 FB15ANEP4 外接检测候选由 A/C 共用，仍需机械复核。J5/J6/J7 默认装配，J8 仍为 DNP。原有三组 Hall 探头/线束、电机/ULN2003、NFC 模块按复用处理，不重复计采购；A/C 只同时运行一种。

新增元件均未下单。**学校件完全未领取，需向 TA 提交表单；不能直接去 E-shop 领取。** 原订单 348739 和 Prototype 1 实收/申请记录不变。未清点可分配库存，因此套件是毛需求，不自动扣除旧订单，也不是要求重复购买已有元件。

供应记录包含精确后缀、小批量包装、MOQ、可见库存、价格、索引时间与补货周期。32 个新增 CAD 型号都有 DigiKey MOQ 1 的可采购记录，但不是锁定库存，下单前需刷新。主板继承件保留原采购证据，需先分配实际库存。

变更已明确记录：ADR 缺货改同封装 ADT；初始停产电容换为现 BOM 型号；音频 LDO 输出改 2.2 µF。GRM219R71E105KA88D 有库存但标为 NRND，量产选型仍需留意生命周期。TL1105 使用 J100019 rev B，旧 PCN 第 79 页是 D310019 图纸替换，不应误读为当前型号停产。下单不默认接受推荐替代品。
