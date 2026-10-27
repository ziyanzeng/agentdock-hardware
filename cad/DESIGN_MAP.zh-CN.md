# 当前设计定位表

[English](DESIGN_MAP.md) · [迭代历史](DESIGN_HISTORY.zh-CN.md) · [CAD 管理](README.zh-CN.md)

当前由 R26 整机评审基线、R29 独立试件几何、S01 条件切片组成，均不是实物制造放行。早期正式 Rev0.1 需求文件保留为历史草案；下面的后续决定是补充，下一次正式发布前需要统一修订。

## 从哪里查设计细节

| 问题 | 当前记录 |
|---|---|
| 原始受控需求 | [AD-MRS-001 中文 Rev0.1](archive/voice-branch/mechanical/enclosure-v0.2.1a/documents/AD-MRS-001_Enclosure_Requirements_ZH_Rev0.1.pdf)，历史草案 |
| 整机实体 | [R26 Fusion](archive/voice-branch/mechanical/enclosure-v0.2.1a/cad/fusion/AgentDock_R26_Magnet_Retention_Review.f3d) |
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
| 外壳 | 四个打印主件；左右永久拼接形成完整底座与可螺钉拆卸上盖 | 材料、胶粘体系、接缝强度与维护 |
| 显示与宽度 | 三槽中心X60/180/300，整机宽360；R05紧凑方向，翻片82×30 | 完整翻页运动、间隙、真实传动器件 |
| 高度与遮挡 | 上盖底/顶Z68/71；前方阅读翻片下缘目标距盖4 mm；卡片座高Z38–83，露出12 | 翻片运动包络、可读性、操作 |
| Hall与电机 | drum侧面埋入式检测，竖直板＋弯脚；内埋电机，后移20/24/60齿轮传动方向 | 弯脚工艺、磁间隙、扭矩、传动与温升 |
| 指示 | 三槽灯＋REC＋VALID外显；诊断灯隐藏 | 导光、遮光与亮度 |
| NFC | 42×45×4卡，插入33，模块宽56，脚孔距46；正向锁钩＋顶部释放 | 圆坑D25.4×0.4仍是试验目标；真实贴片、RF、打印释放力 |
| 按钮 | 24×24×6帽，8总行程，5.5稳定高差；主体宽35／翼宽49／含线端深47.3 | 自动选路、力度/蠕变、真实NKK阈值 |
| 检测开关 | NKK FB15ANEP4图纸外形；锁止分支随动检测；目标压入1.3，独立挡架1.4 | 最坏公差链与已购实物 |
| 排线 | 127 mm 30芯Type A；30 mm 10芯Type A；须计插接、弯曲和维护空间 | 实际路径、开盖余量、麦克风隔振 |
| 打印 | P1S已确认，蓝/橙可选；S01暂按PLA／0.4／纹理PEI | 真实料卷、喷嘴、热床；配合与耐久 |

R29候选上盖增加卡槽释放缺口X=cx+21.1…28.3、Y79.6…84.5，以及按钮Ø2.7孔X=cx±20、Y32。修改在R29配合评审派生文件中，未替换R26，也不宣称适配完全不改的旧上盖。

下一步是带真实NKK开关的N3/B3试印。先记录失败，再修改：机构变化进入R30，只有切片变化进入S02。Fusion只打开当前需要的文件，导出核验后关闭。原生档案、源码、派生文件及证据同次本地提交；远程推送另需授权。

## R30 维护迭代（2026-10-27，未完成）

[R30 A04](assemblies/R30-serviceable/README.zh-CN.md) 保留 R26 尺寸与 R29 控制件，增加四件前后盖、释放扣、固定展示承台及底座按钮支架。前/后胶缝为 X121/X128，前/后拆卸抬升为 9.5/8 mm。[装配审查](assemblies/R30-serviceable/MOUNTING_AUDIT.zh-CN.md) 保留 REC、MIC、光学、读卡/驱动及线束依赖。它不替代打印交付，也不代表整机装配验收。
