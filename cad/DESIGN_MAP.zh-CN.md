# 当前设计定位表

[English](DESIGN_MAP.md) · [迭代历史](DESIGN_HISTORY.zh-CN.md) · [CAD 管理](README.zh-CN.md)

当前由 R30 A40 整机审阅候选、R29 独立试件几何、S01 条件切片组成，均不是实物制造放行。早期正式 Rev0.1 需求文件保留为历史草案；下面的后续决定是补充，下一次正式发布前需要统一修订。

## 从哪里查设计细节

| 问题 | 当前记录 |
|---|---|
| 原始受控需求 | [AD-MRS-001 中文 Rev0.1](archive/voice-branch/mechanical/enclosure-v0.2.1a/documents/AD-MRS-001_Enclosure_Requirements_ZH_Rev0.1.pdf)，历史草案 |
| 整机实体 | [R30 A40 Fusion](assemblies/R30-serviceable/native/AgentDock_R30_A40_NoLightGuides.f3d) |
| 机构和原厂模型的变动原因 | [R01–R29 历史及原始补充记录](DESIGN_HISTORY.zh-CN.md) |
| N3 卡槽、B3 按钮、开关联动与装配 | [R29 中文说明](prototypes/R29-integrable/README.zh-CN.md)、[图示](prototypes/R29-integrable/review.html) |
| 数字检查与实物缺口 | [当前状态](prototypes/R29-integrable/STATUS.md)、[原生几何核验](prototypes/R29-integrable/evidence/geometry-qa.json)、[网格核验](prototypes/R29-integrable/evidence/mesh-qa.json) |
| 当前打印文件 | [S01 P1S／PLA／0.4 mm](prototypes/R29-integrable/slicing/S01-P1S-PLA-04/README.zh-CN.md) |
| 试印结果 | [空白测试记录表](prototypes/R29-integrable/TEST_RECORD.md)，每套打印件复制一份填写 |
| 尺寸与再生成 | [Fusion 当前脚本](tools/AgentDockCAD/AgentDockCAD.py)；原生文件为可编辑 B-Rep 实体，尚非完整约束的参数化特征时间线 |
| 历史文件身份与恢复 | [台账](registry/)、[158份会话导出](archive/live-session-2026-10-26/index.html)、[246份磁盘恢复文件](archive/2026-10-26-fusion-recovery/registry.json) |

## 下次修改必须保留的约束

| 部位 | 当前决定／标称目标 | 尚待关闭 |
|---|---|---|
| 电路配置 | v0.2.0主板＋v0.2.1a Voice A＋MIC-A数字麦克风；不预留模拟麦克风兼容 | 已采购器件、实际PCB尺寸 |
| 外壳 | 两底座件、四盖板主件；每缝两段短燕尾及共五个一体锁肩形成底座、前盖、后盖；侧卡扣维护拆卸 | 打印配合、齐平度、接缝强度和卡扣寿命 |
| 显示与宽度 | 三槽中心 X60/180/300；外壳加厚后 361.6×181.6；翻片 82×30 | 完整翻页运动、间隙和实际传动件 |
| 高度与遮挡 | 前盖/高后缘顶 Z72；后盖托盘 Z62–66；固定显示台 Z71，正面翻片间隙 4 mm；卡片 Z38–83 | 实物翘曲、翻片运动和可读性 |
| Hall与电机 | drum侧面埋入式检测，竖直板＋弯脚；内埋电机，后移20/24/60齿轮传动方向 | 弯脚工艺、磁间隙、扭矩、传动与温升 |
| 麦克风 | MIC-A 竖装在底座前壁；外声孔 Ø2.5，X241.8/Z21.5；盖板独立 | 密封/预压、最终排线触点和声学实测 |
| REC | A19 底座支撑的短行程帽及新增 TL1105AF100Q，经原 J8 输入；保留板载 SW4 | 线束/断开点、导通/回弹及独立止挡标定/防松 |
| 指示 | A40 外显状态灯为零；板载灯仅内部调试，禁止导光方案 | 外接通孔灯需要明确电路/接口修订；[决定](assemblies/R30-serviceable/INDICATOR_DECISION.zh-CN.md) |
| NFC | 42×45×4卡，插入33，模块宽56，脚孔距46；正向锁钩＋顶部释放 | 圆坑D25.4×0.4仍是试验目标；真实贴片、RF、打印释放力 |
| 读卡板 | A25 独立打印背框、侧向短榫、顶部弹片；1.6 mm 板厚为假设 | 实际板边/天线/接头；打印配合和读卡测试 |
| 选择键支撑/主板 | A34 可拆桥架模块，3.2 高开放挡边和盖板限位；四颗主板 M3 已建模 | 打印/保持公差、真实五金和线束可达；[维护说明](assemblies/R30-serviceable/BOARD_SERVICE.zh-CN.md) |
| 按钮 | 24×24×6帽，8总行程，5.5稳定高差；R29核心主体宽35／翼宽49／含线端深47.3；A34支撑包络见BOARD_SERVICE | 自动选路、力度/蠕变、真实NKK阈值 |
| 检测开关 | NKK FB15ANEP4图纸外形；锁止分支随动检测；目标压入1.3，独立挡架1.4 | 最坏公差链与已购实物 |
| 排线 | 30 芯 127 mm 异面候选；MIC 10 芯 127±4 mm 异面候选，A39 外部路径 115–127 mm | 针序、插入量、弯曲半径、应力释放、完整走线及实测未关闭 |
| 打印 | P1S已确认，蓝/橙可选；S01暂按PLA／0.4／纹理PEI | 真实料卷、喷嘴、热床；配合与耐久 |

R29候选上盖增加卡槽释放缺口X=cx+21.1…28.3、Y79.6…84.5，以及按钮Ø2.7孔X=cx±20、Y32。修改在R29配合评审派生文件中，未替换R26，也不宣称适配完全不改的旧上盖。

下一步是带真实NKK开关的N3/B3试印。先记录失败，再修改：机构变化进入R30，只有切片变化进入S02。Fusion只打开当前需要的文件，导出核验后关闭。原生档案、源码、派生文件及证据同次本地提交；该长期 CAD 分支正常推送已有持续授权，仍须核对 SSH 远端。

## R30 当前迭代

[R30 A40](assemblies/R30-serviceable/README.zh-CN.md) 落实中的 [最新评审要求](assemblies/R30-serviceable/REVIEW_2026-10-27.zh-CN.md)。底座/前盖接缝 X121，后盖 X112.5；前/后盖规定抬升 9.5/1.2 mm。新增外壳静态及 132 个拆盖位置通过；安装审查、打印工艺和实物验收仍开放。当前打印交付仍为 R29/S01。

独立新增 [P02 翻页底座接口试件](prototypes/P02-flip-mount/README.zh-CN.md)及[条件试印包](deliverables/AgentDock_P02_A37_P1S_PLA_04.zip)。P02 不替代 N3/B3；全框架朝向与 A37 导向角修复见[可打印性记录](assemblies/R30-serviceable/PRINTABILITY.zh-CN.md)。

当前六主件工艺候选：[P03](assemblies/R30-serviceable/SHELL_PRINT_PLAN.zh-CN.md)。几何仍为 A37，实物制造尚未验收。
