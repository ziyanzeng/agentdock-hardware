# 当前设计定位表

[复盘与删除项](DESIGN_RESET_REVIEW_2026-10-28.zh-CN.md)：下文早期尺寸／机构记录须结合A43清理结果阅读；排线不用专用固定件，F03并入F04，F06并入F07。

[English](DESIGN_MAP.md) · [迭代历史](DESIGN_HISTORY.zh-CN.md) · [CAD 管理](README.zh-CN.md)

当前为R30 A43整机审阅候选＋P05两盘X1 Carbon条件试件；停止设计，等待实测。正式需求／MDD／二维与制造验收未全部关闭。

## 从哪里查设计细节

| 问题 | 当前记录 |
|---|---|
| 原始受控需求 | [AD-MRS-001 中文 Rev0.1](archive/voice-branch/mechanical/enclosure-v0.2.1a/documents/AD-MRS-001_Enclosure_Requirements_ZH_Rev0.1.pdf)，历史草案 |
| 整机实体 | [A43 Fusion](assemblies/R30-serviceable/native/AgentDock_R30_A43_PrintCleanSupports.f3d) |
| 机构和原厂模型的变动原因 | [R01–R29 历史及原始补充记录](DESIGN_HISTORY.zh-CN.md) |
| NFC和按钮装配 | [P05](prototypes/P05-cleanup/README.zh-CN.md) |
| 数字检查与实物缺口 | [当前切片核验](prototypes/P05-cleanup/evidence/toolpath-qa.json)、[原生几何核验](prototypes/R29-integrable/evidence/geometry-qa.json)、[网格核验](prototypes/P05-cleanup/evidence/mesh-qa.json) |
| 当前试印 | [P05 X1 Carbon](prototypes/P05-cleanup/README.zh-CN.md) |
| 试印结果 | [空白测试记录表](prototypes/P05-cleanup/TEST_RECORD.zh-CN.md)，每套打印件复制一份填写 |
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
| NFC | 42×45×4卡，当前Z72盖板下插入34，模块宽56，脚孔距46；正向锁钩＋顶部释放 | 圆坑D25.4×0.4仍是试验目标；真实贴片、RF、打印释放力 |
| 读卡板 | A25 独立打印背框、侧向短榫、顶部弹片；1.6 mm 板厚为假设 | 实际板边/天线/接头；打印配合和读卡测试 |
| 选择键支撑/主板 | A43每槽导向与双桥一体的可拆模块，3.2 高开放挡边和盖板限位；四颗主板 M3 已建模 | 打印/保持公差、真实五金和线束可达；[维护说明](assemblies/R30-serviceable/BOARD_SERVICE.zh-CN.md) |
| 按钮 | 24×24×6帽，8总行程，5.5稳定高差；R29核心主体宽35／翼宽49／含线端深47.3；A43支撑包络与装配见P05 | 自动选路、力度/蠕变、真实NKK阈值 |
| 检测开关 | NKK FB15ANEP4图纸外形；锁止分支随动检测；目标压入1.3，独立挡架1.4 | 最坏公差链与已购实物 |
| 排线 | 30 芯 127 mm 异面候选；MIC 10 芯 127±4 mm 异面候选，A39 外部路径 115–127 mm | 不设专用固定件；针序、插入量、弯曲半径、完整走线及实测未关闭 |
| 打印 | X1 Carbon，学校张贴0.4 mm设置；P05假设PLA／纹理PEI，两盘试件 | 现场料卷／热床；清支撑、配合和耐久实测 |

旧R29位于Y32的盖板螺钉孔已退役。P05使用独立4 mm开孔检具，模拟Z68–72盖板，与整体导向顶面留标称0.3 mm；NFC拨片让位保留。不要使用旧3 mm检具固定步骤。

下一证据是P05实物、真实NKK通断及清理装配记录。先记录失败再讨论改动，不安排自动下一轮设计。Fusion只开必要文件，保存核验后关闭；继续同一长期CAD分支的已授权正常推送。

## 当前与历史研究

[A43](assemblies/R30-serviceable/README.zh-CN.md)保留短外壳接缝、后盖三面支撑和前壁麦克风；本轮以[精简复盘](DESIGN_RESET_REVIEW_2026-10-28.zh-CN.md)为准。P02／P03为旧P1S研究，P04撤回，当前只选[P05](prototypes/P05-cleanup/README.zh-CN.md)。整机制造和完整线束验收仍开放。
