# 两种电源方案：外露引脚与 60 × 100 mm 重排

> Option B LDO 已选为 v0.1.0，并复制到权威根目录 `pcb/`。这里保留比较/审阅历史，后续主板修改使用根工程。见[已选版本](../../../releases/v0.1.0/README.zh-CN.md)。

[English](README.md) · [布局与验收](relayout.zh-CN.md) · [推算](engineering.zh-CN.md) · [DigiKey 采购核对](procurement.zh-CN.md) · [基线缺项](../../TBD.zh-CN.md)

**推荐 A 方案作为后续方向；B 是低负载、受散热限制的对照。两者均为评审模型，尚未批准制板。** 本次独立分支为 `modeling/two-power-options-leaded-protection-relayout`。

根目录 `pcb/` 保持 **64f5387** / `r1-pre-power-tbd-20260928` 完全不变。两案分别从该基线发展；本分支接续旧 60 mm 方案 `5bac4c6`，进行整板排布和布线重绘，没有将任何方案覆盖到基线。

| 项目 | [A：TPS62160 Buck](option-a-buck/README.zh-CN.md) | [B：LDL1117 LDO](option-b-ldo/README.zh-CN.md) |
|---|---|---|
| 3.3 V 负载预算 | 0.6 A，须实测 | 先按持续 ≤0.2 A，须验证温升 |
| 稳压器封装 | DGK VSSOP-8，侧面引脚外露，无底部散热焊盘 | SOT-223，外露引脚及输出散热片 |
| 新增数量 / 总数量 | 44 / 122 | 39 / 117 |
| 0.6 A 时转换损耗估计 | 假设效率 90–85%，约 0.22–0.35 W | 5 V 时 1.02 W；5.5 V 时 1.32 W |
| PCB | 60 × 100 mm，四层 | 相同边界与功能编组 |
| 共同输入保护 | TPS259630DDAR + LM74700QDBVTQ1 + AO3404A | 相同 |

TPS259630 的八个 SOIC 引脚可以直接观察，**但底部仍有必须焊接的隐藏散热焊盘**；另外增加理想二极管级实现防回灌。TPS62160 用于替换缺货 AP63203，已重新设计反馈、电感和 PCB，**不是原位引脚兼容替换**。

## 五分钟了解当前状态

1. 看[布局修改和验收项](relayout.zh-CN.md)。
2. 打开 [A 工程](option-a-buck/pcb/agentslot_g431.kicad_pro) 或 [B 工程](option-b-ldo/pcb/agentslot_g431.kicad_pro)，均有一张分模块原理图和对应 PCB。
3. 比较 [A BOM](option-a-buck/BOM.zh-CN.md) / [B BOM](option-b-ldo/BOM.zh-CN.md)：新增元件都有完整料号和 DigiKey 链接，但尚未下单；库存含缓存页面证据，购买前须刷新。
4. 当前检查与文件哈希见 [verification.json](verification.json) 和各案 `review/relayout/`。旧 `review/*60*` 图片和报告属于上一版排布，不能证明本版状态。
5. TA 确认后再决定是否升级基线、导出生产文件。

## TA 需要讨论

- [ ] 确定 Buck 方向，实测 MCU、三个 NFC、Hall 负载。
- [ ] 复核输入欠压/过压/限流、默认关闭、故障锁存和短路测试。
- [ ] 完成 USB-C **5 V / 3 A 授权检测**与授权丢失固件；保护阈值不等于电脑允许取电电流。
- [ ] 复核 Buck 高频回路、反馈、地回流、细引出、散热焊盘钢网和 MLCC 有效容量。
- [ ] 冻结基线 LED、排针及线束料号；购买前复核销售方和 DigiKey 库存。
- [ ] 测机构保持力/反驱，决定机械卡位；Hall 回零不能替代机械保持。

自动化入口：`python3 proposals/power-options/tools/check_snapshot.py` 和 `python3 tools/hw.py check`。原生文件在 `option-*/pcb/`，料号在 `new-parts.json`，位置在 `placement.json`，当前证据在 `review/relayout/`。使用 KiCad 10.0.6 标准库；L1 自定义焊盘仍需独立复核，尚无经过验证的厂家 3D 外形。工具目录的一次性构建脚本可能重置编辑结果，不应作为日常重建命令。中英文文档同步维护。

没有生成 Gerber 或下单包，没有改 firmware 仓库。
