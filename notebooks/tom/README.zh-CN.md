# Tom — 2026年9月硬件设计Notebook

[English](README.md) · [来源索引](sources/README.zh-CN.md) · [后续模板](TEMPLATE.zh-CN.md) · [当前设计说明](../../docs/zh/index.md)

**回溯整理，实际记录于2026-10-01。** 这是Ziyan Zeng（Tom）的24篇英文正式记录及24篇中文对应版，覆盖硬件与整机设计。Codex辅助重建，团队原文、助手工作、Tom决定与实物测试分别归因；未知工时和出席者不补造。另两位成员的目录由其本人维护。

文件名为证据支持的事件日期，时区America/Chicago。单独文件时间只能支持推断区间。Git提交保留真实时间；9月30日BOM成果实际在10月1日保存提交。标注“建议／决定／实现／计算／软件检查／实物测量”，不把准备当通过。

证据类型对照：Proposal／Recommendation＝建议或候选；Decision＝已决定；Implementation＝已实现；Calculation＝计算结果；Software check／CAD equivalence＝软件检查／电气等价；Physical measurement＝实物测量。

## 日期索引

| 日期 | 主题 | 证据锚点 |
|---|---|---|
| 2026-09-08 | [课程原理图与 PCB 方法准备](2026-09-08-cad-methods.zh-CN.md) | S01 metadata; inferred |
| 2026-09-11 | [作业提交快照：USB、线宽与测试点](2026-09-11-cad-submission.zh-CN.md) | S14 submission metadata; inferred |
| 2026-09-14 | [固定 NFC 卡槽与独立翻页显示](2026-09-14-fixed-slots-and-flip-display.zh-CN.md) | S03 dated body |
| 2026-09-16 | [焊接作业：LED、USB 与电机分阶段测试准备](2026-09-16-soldering-test-preparation.zh-CN.md) | S02 dated preparation |
| 2026-09-17 | [七个子系统边界与回归5V USB供电](2026-09-17-architecture-and-5v-revision.zh-CN.md) | S04–S06 revision chain |
| 2026-09-18 | [G431引脚预算与现实的动作时间](2026-09-18-mcu-budget-and-motion.zh-CN.md) | S07/S08/S13 proposal |
| 2026-09-22 | [上位机必须区分目标状态与实际显示状态](2026-09-22-host-device-state-contract.zh-CN.md) | S12 dated execution contract |
| 2026-09-24 | [团队分工草案与硬件交接标准](2026-09-24-team-hardware-handoffs.zh-CN.md) | S09 unsigned draft |
| 2026-09-25 | [将元件规格转为引脚与BOM计划](2026-09-25-component-specification-review.zh-CN.md) | S16 / 4bd1557; Sep 25–27 window |
| 2026-09-27 | [首个50×100mm R1审阅基线与仓库分离](2026-09-27-r1-baseline-and-repositories.zh-CN.md) | 4bd1557 / a3803d0 |
| 2026-09-28 | [英文协作仓库与决策导向的审阅准备](2026-09-28-collaboration-and-review-agenda.zh-CN.md) | 185d951–513e41a / S10 |
| 2026-09-28 | [外置电机驱动、正确线宽与方形测试点](2026-09-28-external-motors-widths-and-testpoints.zh-CN.md) | 881c96c |
| 2026-09-28 | [Mac USB供电与断电保持的证据要求](2026-09-28-mac-power-and-mechanical-retention.zh-CN.md) | 6ee0dc2 |
| 2026-09-28 | [三个远端Hall探头与三块外置NFC](2026-09-28-remote-hall-and-nfc.zh-CN.md) | 1e08573 → a458138 |
| 2026-09-28 | [紧凑器件编组与尚未定稿的整机空间](2026-09-28-compact-layout-and-mechanical-space.zh-CN.md) | a458138 |
| 2026-09-28 | [在电源方案实验前冻结未完成基线](2026-09-28-pre-power-freeze.zh-CN.md) | 64f5387 / frozen tag |
| 2026-09-29 | [Buck／LDO对比与60×100mm扩板布线](2026-09-29-power-options-and-60mm-routing.zh-CN.md) | f738acc → 5bac4c6 |
| 2026-09-29 | [外露引脚保护器件与双方案全板重排](2026-09-29-leaded-protection-and-full-relayout.zh-CN.md) | 2714c3b |
| 2026-09-29 | [限流、启动、储能与VBUS检测推算](2026-09-29-power-chain-calculations.zh-CN.md) | 2714c3b calculations |
| 2026-09-29 | [短线编组、专用接地符号与Hall易读图](2026-09-29-compact-schematic-review.zh-CN.md) | fd144eb / Hall report |
| 2026-09-29 | [回应TA的USB长度、CC与NFC复位问题](2026-09-29-ta-usb-cc-nfc-review.zh-CN.md) | e58c9d9 |
| 2026-09-29 | [选定LDO并提升为v0.1.0](2026-09-29-ldo-v010-selection.zh-CN.md) | 31328a9 → 33f9a84 |
| 2026-09-30 | [单套BOM、已购库存与学校核领边界](2026-09-30-one-system-procurement.zh-CN.md) | Sep 30 evidence / Oct 1 commit |
| 2026-09-30 | [制造筛查、PCBWay待审核与两种板交付](2026-09-30-manufacturing-screening-and-pcbway.zh-CN.md) | 23:19 UTC supplier snapshot |

## 关键转折

- 9月14–18日：固定卡槽与独立翻片；否决12V路线，回归单线5V USB；G431预算与15秒目标替代过早的2秒假设。
- 9月22–24日：命令ACK不等于机械完成；主机／适配／固件共同确认接口，分工文件仍为草案。
- 9月25–28日：从规格与50mm部分PCB走向外置驱动、三NFC、远端Hall与启动回零；方形测试点、0805 LED及紧凑电阻编组。
- 9月28日晚–29日：冻结缺电源基线，独立Buck/LDO、扩至60mm并全板重排；外露脚eFuse替换必须同时恢复防回灌。
- 9月29日：短线易读图，USB无蛇形布局匹配，CC内部Rd和NFC主动高电平运行；LDO选为v0.1.0，物理验收未关闭。
- 9月30日：按单套采购；主板送审当时待审核且未付款，三块Hall必须独立制造行项。

## 证据缺口与不得推断的事项

- 9月1–7日没有已审阅硬件记录；9–10日仅由作业准备涵盖；12–13日只能确定资料已存在；15、19–21、23、26日没有足够独立事件证据。没有为了填满日历制造日记。
- 早期作业及9月25日规格日期部分依赖文件时间；不能补出精确会话、参与者或工时。Word核心属性沿用模板不是完成日期。
- 9月28日议程不是会议纪要；9月24日合同审阅不能证明签署或建议负责人已经接受。
- 没有已恢复的板上USB／三电机／RF共存／Hall重复性／LDO温升原始实测。测试计划、编译和ERC/DRC不是实物结果。
- 旧机械STEP只有占位；没有确认的完整外壳、全行程碰撞检查、打印配合或断电保持力矩。电机家庭参数和卖家尺寸不等于所购批次测量。
- HiLetgo内部复位偏置与实物线序未关闭；S50与NTAG215使用流程不能自动视为兼容。实际收到多少元件未知。
- Mac允许取电量和软件限载尚待证明；≤0.2A LDO是条件审阅限制，不是热验收结果。
- PCBWay状态只代表9月30日快照；无付款、投产或制造批准证据。课程转译规则的环宽／间距发现及实际4层规则适用性仍待解决。

## 历史恢复与后续记录

[v0.1.0 original tree](https://github.com/ziyanzeng/agentdock-hardware/tree/33f9a84da829732c5e2d785affbf45659f0e3aff) · [current checks](../../validation/verification.json) · [migration map](../../validation/repository-migration.json)

旧Buck／重复LDO不在main另设工程归档，固定提交及`r1-pre-power-tbd-20260928`、`v0.1.0`标签可恢复。恢复到新分支或独立checkout，不覆盖现役文件。后续每次硬件工作用模板补记录，追加更正日期／原因并链接被替代结论；本月补录不冒充当时签署的原始日志。

## 10月续录

[2026-10-01 — repository cleanup / 仓库整理](2026-10-01-repository-cleanup-and-notebook-reconstruction.zh-CN.md)

[2026-10-27 — R30 维护与装配迭代](2026-10-27-r30-serviceable-iteration.zh-CN.md)

[2026-10-28 — A39 MIC 路径与 A40 指示灯删除](2026-10-28-cad-routing-indicators.zh-CN.md)

[2026-10-28 — 制造复盘、结构精简及X1 Carbon试印](2026-10-28-cad-cleanup-x1c.zh-CN.md)

[2026-10-29 — R31 PCB、整机精简与按钮下沉](2026-10-29-r31-controls-pcb.zh-CN.md)

[2026-10-30 — A12 紧凑整机、居中 NFC 卡片与五盘打印](2026-10-30-a12-compact-nfc.zh-CN.md)

| 2026-10-30 | [A13：内藏读卡器与螺丝固定 PCB](2026-10-30-a13-internal-nfc-screw-mount.zh-CN.md) | 本轮用户决定与 A13 数字证据 |

| 2026-10-30 | [A14：左右侧扣、内凹 USB 与 PCB 攻丝安装座](2026-10-30-a14-side-clips-usb-tapped-seats.zh-CN.md) | 本轮用户决定与数字证据 |

[2026-10-30 — A14 S02 五盘打印提速](2026-10-30-a14-s02-print-speed.zh-CN.md)

[2026-10-30 — A15/A16：底座 NFC、外露卡扣与均匀速度](2026-10-30-a15-a16-base-nfc-side-release.zh-CN.md)

[2026-10-30 — A17/A18：插接、开放后部、八状态和分色](2026-10-30-a17-a18-beams-open-eight-colors.zh-CN.md)

[2026-10-30 — A19: 12 片、重力 home、保留 01／02](2026-10-30-a19-twelve-gravity-home.zh-CN.md)

[2026-10-31 — A20: 02 盘支架修复与增量补打](2026-10-31-a20-plate02-mount-repair.zh-CN.md)
