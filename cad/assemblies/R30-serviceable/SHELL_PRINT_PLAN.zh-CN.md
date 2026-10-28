# 六个外壳主件的打印工艺研究 — P03

**历史研究，不在本次打印清单。**学校现确认X1 Carbon；以下A37／P1S切片不要直接拿去打印。A43为当前模型，明日仅选[P05两盘试件](../../prototypes/P05-cleanup/README.zh-CN.md)，未承诺整机两三盘。

[English](SHELL_PRINT_PLAN.md) · [当前总成](README.zh-CN.md) · [打印研究](PRINTABILITY.zh-CN.md)

**A40 更新：**右前盖已经取消导光孔；以下 P03 该件网格/路径不适用于 A40，打印前需从 A40 重新生成。以下工艺结果只描述 A37 几何。[变更记录](INDICATOR_DECISION.zh-CN.md)。

**这是 A37 标称几何的工艺候选，不是整机制造放行。** 六个主件均已导出闭合单连通网格；比较了十种平放朝向，再增加右后盖 45° 斜放。未缩放、未修改机械几何，A37 本地及私有 Fusion 文件保持原样。临时导出文档已关闭，打印研究的派生文件由 Git 追踪。

使用既有条件：P1S、Generic PLA、0.4 mm 喷嘴、纹理 PEI 板、0.16 mm 层高、4 圈墙、25% gyroid、普通自动支撑、3 mm 外裙边。学校真实料卷、喷嘴和热床仍待核对。没有连接或启动打印机。

## 选择与代价

| 主件 | 朝向 | 估计重量 | 估计时长 | 含线宽的最小床边余量 |
|---|---|---:|---:|---:|
| [底座左件](manufacturing/P03-shell-study/sliced-study/BASE_L_Z_up_study.gcode.3mf) | 正放（装配 Z 向上） | 182.61 g | 13 h 57 min | 31.466 mm |
| [底座右件](manufacturing/P03-shell-study/sliced-study/BASE_R_Z_up_study.gcode.3mf) | 正放（装配 Z 向上） | 301.62 g | 22 h 37 min | 4.609 mm |
| [前盖左件](manufacturing/P03-shell-study/sliced-study/FRONT_L_Z_up_study.gcode.3mf) | 正放（装配 Z 向上） | 41.17 g | 3 h 24 min | 56.551 mm |
| [前盖右件](manufacturing/P03-shell-study/sliced-study/FRONT_R_Z_up_study.gcode.3mf) | 正放（装配 Z 向上） | 75.05 g | 6 h 01 min | 4.609 mm |
| [后盖左件](manufacturing/P03-shell-study/sliced-study/REAR_L_Z_up_study.gcode.3mf) | 正放（装配 Z 向上） | 36.76 g | 3 h 03 min | 59.437 mm |
| [后盖右件](manufacturing/P03-shell-diagonal/sliced-study/REAR_R_Z_up_R45_study.gcode.3mf) | 正放；床面内转 45° | 74.58 g | 5 h 56 min | 7.248 mm |

六盘估计总计 **711.79 g、55 h 00 min**，仅包含六件外壳；不包含机构、电子、光学件、试错耗材、人工后处理和装配时间。每盘单色即可。耗时是切片器估计，不能当作学校排队或实打完成时间。

- 右后盖长度 248 mm。轴向摆放时含裙边/支撑的最小床边余量仅 1.086 mm；45° 斜放后为 7.248 mm，增加约 0.77 g / 150 s。因此选择斜放，不削短零件或牺牲拼缝。
- 前盖倒放虽然省材料，但右件五个 Ø3.8 mm 光窗沉孔里均生成支撑，涉及打印 Z0.2–3.08 mm；正放时在面板厚度范围内该保守孔道包络的支撑接触数为零。左右前盖统一正放，让可见面使用相同工艺。不能把“用料最少”直接当作最佳朝向。
- 后盖正放仍有托盘下方支撑；首层实际模型接触主要在裙边附近。需要记录粘附、翘曲和支撑拆除，不能因切片无警告就假定好打印。

## 数据与核验范围

[已选工艺及哈希](manufacturing/P03-shell-study/evidence/selected-process.json)、[十朝向核验](manufacturing/P03-shell-study/evidence/toolpath-qa.json)、[斜放核验](manufacturing/P03-shell-diagonal/evidence/toolpath-qa.json)、[光窗支撑比较](manufacturing/P03-shell-study/evidence/window-support-qa.json)。原比例 STL、毫米制输入 3MF、完整配置、切片产物、日志、截图和实际层 SVG 均随目录保存；备用/失败导出放在 attempt01，不作为当前输入。

全部十一份切片通过 CRC、G-code MD5、指定配置、单对象、床面与禁区检查，切片器无警告。边界包含模型、支撑和裙边线宽；不涵盖 CHANGE_LAYER 之前的机器启动擦拭/排料动作。闭合边、绕向、单连通及网格尺寸通过，不是全局自交扫描或力学证明。

首次严格体积相等检查在后盖倒放时停止：API 体积估计变化最大约 0.014 mm³。保留失败记录，随后使用逆刚体变换后的双向实体差集检查，全部为零；网格体积与原生值偏差小于 0.004%。本次没有通过缩放来消除误差，也没有改变原生文件。

## 打印和装配后仍须验证

1. 先核对材料/喷嘴/热床；改变任一条件必须重切，不直接运行此研究 G-code。
2. 在耗费整壳材料前完成已有 N3/B3 和 P02 独立试件。外壳自身的短燕尾、卡扣及接缝平齐仍需要对应试片，P02 并不验证这些外壳接缝。
3. 大件冷却后取下，去支撑、裙边；记录四角翘曲、对角线和接缝台阶。先干装，不用胶或螺钉强行拉合。
4. 重点清理盖板下方、短燕尾、开放螺母槽及卡扣根部。不要把导光孔、定位面或承力面随意磨大。五个光孔仍需实测通径和光窗配合。
5. 合拢后记录三面支撑、前后盖独立拆卸、翻片下缘净空、关盖对选择键的保持、前壁麦克风通道和实际线束。支撑清理/翘曲可能改变配合，现有 CAD 路径不能替代实装。

[待测记录](manufacturing/P03-shell-study/TEST_RECORD.zh-CN.md)。本阶段没有实打、胶接、卡扣寿命或封闭温升结果。
