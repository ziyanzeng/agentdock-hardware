# A11 逐件制造审阅

[English](MANUFACTURING_REVIEW.md)

当前选择为 [A11九盘编号版](manufacturing/A11-labeled/README.zh-CN.md)。沿用 A10 全部打印方向与盘内位置，46 件增加浅凹字；其他87件网格一致。下表保留 A09 的方向来源，当前模型／哈希／编号以 A11 的 parts.csv、packing.json 及 ASSEMBLY_IDS.zh-CN.md 为准。

当前 133 个打印实体；下表逐一对应 Fusion 实体、已选方向和实际切片代表。几何未变的件继承 A06 记录，惰轮改平放，A07 更新三只大齿轮，A08 替换两个底座并删去十个独立件。全部当前方向都未生成 Support 类型路径。桥接路径不等于支撑，切片没有证明桥接质量、尺寸配合或受力。

[完整方向／哈希／切片关联](manufacturing/A09-candidate/evidence/part-orientations.json)

配置：X1 Carbon、PLA、0.4 mm 喷嘴、0.16 mm 层高、四圈墙、纹理 PEI；自动支撑启用以暴露悬空需求。记录中的 support_used 字段只反映启用设置，实际结论来自 Support 路径数和支撑用时。未连接打印机，没有发送打印或制作 prototype。

| 功能组 | 保留、合并与配合决定 |
|---|---|
| leaf | 保留薄翻片与铰接功能，宽面朝下；实测 0.5 mm 薄片、铰接配合和释放时序。 |
| drum | 保留 24 个翻片支点和 D 孔，圆盘平放；实测孔轴、翻片间距和轴配合。 |
| motor | 保留 20 齿齿形和电机轴接口，平放；实测电机轴配合。 |
| gear | A07 删除外侧夹紧轮毂及合计六个五金，平面朝下；保留 D 孔和约 3.875 mm 轴向长度，实测胶接轴向保持、扭矩和薄轴承颈。 |
| idler | 平放替代齿尖站立；保留齿形、轴承孔，实测轴承配合与回差。 |
| index | 一个带 D 孔及矩形磁铁槽的圆轮毂替代盖片夹具，实测胶固定和 Hall 阈值。 |
| cover | 带通孔的平盖板，独立保留用于接线维护；实测翘曲及后续键帽／LED 让位。 |
| mic | 开口矩形支架固定前麦克风并留出排线；实测声学密封与插线。 |
| hall | 开窗平背板，取消多层夹具；实测板和弯折引脚、磁感应基准。 |
| driver | 普通矩形板垫，无专用包围笼；核实板底让位与胶兼容。 |
| reader | 竖直平背板保留天线位置；核实实际 RC522 外形及 RF 间距。 |
| base | 底／墙／柱组成左右一体半壳，底面贴床；短凸点替代墙板拼装及底拼板，实测底面平整、USB 顶桥接和中缝胶接。 |
| beam | 直梁仅保留开关引脚让位和定位点；与立柱分开避免大跨度悬空，实测板落座、下沉深度和按压力。 |
| splice | 一块平控制梁拼板，保留以便两段梁独立放入打印板；实测胶强度。 |
| flipleft | 带电机／轴承／惰轮孔的平承力板，平放；实测 10.2 mm 轴承座、轴线和弯曲刚度。 |
| flipright | 带轴承孔的直矩形柱，平放；实测轴承保持及侧向刚度。 |
| flipbottom | 普通底梁定位两侧翻页支撑，独立保留以便轴线调整后胶接。 |
| fliptop | 可拆直顶梁保留必要释放舌及两个定位点；实测 3.0/3.4 mm 柱／孔配合和释放时序。 |
| shelf | 水平直板托住 Hall 背板，独立保留便于调整；实测对位及胶面积。 |
| nfcguide | 直背板、直导轨和底挡，无卡扣；32×3 mm 卡对应标称 32.6 mm 宽、3.6 mm 深通道，实测插拔。 |
| nfcfront | 独立平前挡板避免形成需内部支撑的闭槽，卡片试配后再粘接。 |
| nfccard | 32×60×3 mm 卡片，Ø26×2 mm 深槽、底厚1 mm，贴片暂缓；实测平整度，贴标签后再测 RF。 |

| ID | Fusion 实体路径 | 组 | 打印外廓 mm | 上向轴 | 切片代表 | 支撑路径 |
|---|---|---|---|---|---|---|
| R31-P001 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_09 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 8.3e-19, -0.26, 0.97 | R31-P001 | 0 |
| R31-P002 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_10 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 0, 1 | R31-P001 | 0 |
| R31-P003 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_11 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P004 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_12 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.1e-15, 0.87, 0.5 | R31-P001 | 0 |
| R31-P005 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_13 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P006 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_14 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P007 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_15 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P008 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_16 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -4.9e-16, 0.26, 0.97 | R31-P001 | 0 |
| R31-P009 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_17 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P010 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_18 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -7.2e-16, 0.5, 0.87 | R31-P001 | 0 |
| R31-P011 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_19 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -9.2e-16, 0.71, 0.71 | R31-P011 | 0 |
| R31-P012 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_20 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, 0.26 | R31-P012 | 0 |
| R31-P013 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_21 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P014 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_22 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P015 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_23 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P016 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_24 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P017 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_25 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P018 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_26 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P019 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_27 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, -0.26 | R31-P019 | 0 |
| R31-P020 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_28 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 6.4e-16, -0.97, 0.26 | R31-P001 | 0 |
| R31-P021 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_29 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P021 | 0 |
| R31-P022 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_30 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 5.6e-16, -0.87, 0.5 | R31-P001 | 0 |
| R31-P023 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_31 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 4.1e-16, -0.71, 0.71 | R31-P019 | 0 |
| R31-P024 | `AD-MA-105_COMPACT_FLIP_SLOT1:1+flap_24_32 (4):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 2.2e-16, -0.5, 0.87 | R31-P001 | 0 |
| R31-P025 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_09 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 8.3e-19, -0.26, 0.97 | R31-P001 | 0 |
| R31-P026 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_10 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 0, 1 | R31-P001 | 0 |
| R31-P027 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_11 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P028 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_12 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.1e-15, 0.87, 0.5 | R31-P001 | 0 |
| R31-P029 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_13 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P030 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_14 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P031 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_15 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P032 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_16 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -4.9e-16, 0.26, 0.97 | R31-P001 | 0 |
| R31-P033 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_17 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P034 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_18 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -7.2e-16, 0.5, 0.87 | R31-P001 | 0 |
| R31-P035 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_19 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -9.2e-16, 0.71, 0.71 | R31-P011 | 0 |
| R31-P036 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_20 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, 0.26 | R31-P012 | 0 |
| R31-P037 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_21 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P038 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_22 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P039 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_23 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P040 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_24 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P041 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_25 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P042 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_26 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P043 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_27 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, -0.26 | R31-P019 | 0 |
| R31-P044 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_28 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 6.4e-16, -0.97, 0.26 | R31-P001 | 0 |
| R31-P045 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_29 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P021 | 0 |
| R31-P046 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_30 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 5.6e-16, -0.87, 0.5 | R31-P001 | 0 |
| R31-P047 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_31 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 4.1e-16, -0.71, 0.71 | R31-P019 | 0 |
| R31-P048 | `AD-MA-105_COMPACT_FLIP_SLOT2:1+flap_24_32 (5):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 2.2e-16, -0.5, 0.87 | R31-P001 | 0 |
| R31-P049 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_09 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 8.3e-19, -0.26, 0.97 | R31-P001 | 0 |
| R31-P050 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_10 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 0, 1 | R31-P001 | 0 |
| R31-P051 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_11 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P052 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_12 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.1e-15, 0.87, 0.5 | R31-P001 | 0 |
| R31-P053 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_13 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P054 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_14 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P055 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_15 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P056 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_16 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -4.9e-16, 0.26, 0.97 | R31-P001 | 0 |
| R31-P057 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_17 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P058 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_18 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -7.2e-16, 0.5, 0.87 | R31-P001 | 0 |
| R31-P059 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_19 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -9.2e-16, 0.71, 0.71 | R31-P011 | 0 |
| R31-P060 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_20 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, 0.26 | R31-P012 | 0 |
| R31-P061 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_21 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P062 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_22 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P063 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_23 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P064 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_24 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P065 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_25 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P066 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_26 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P001 | 0 |
| R31-P067 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_27 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | -1.2e-15, 0.97, -0.26 | R31-P019 | 0 |
| R31-P068 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_28 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 6.4e-16, -0.97, 0.26 | R31-P001 | 0 |
| R31-P069 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_29 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 0, 1, 0 | R31-P021 | 0 |
| R31-P070 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_30 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 5.6e-16, -0.87, 0.5 | R31-P001 | 0 |
| R31-P071 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_31 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 4.1e-16, -0.71, 0.71 | R31-P019 | 0 |
| R31-P072 | `AD-MA-105_COMPACT_FLIP_SLOT3:1+flap_24_32 (6):1/Tall_leaf_82x30_preserved_hinge` | leaf | 82.00 × 30.00 × 0.50 | 2.2e-16, -0.5, 0.87 | R31-P001 | 0 |
| R31-P073 | `AD-R19_DRUM_L_S1:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P074 | `AD-R19_DRUM_R_S1:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P075 | `AD-R19_GEAR_MOTOR_S1:1/MOTOR_20T` | motor | 22.00 × 22.00 × 2.00 | 1, 0, 0 | R31-P075 | 0 |
| R31-P076 | `AD-R19_GEAR_DRUM_S1:1/DRUM_60T` | gear | 62.00 × 62.00 × 3.88 | 1, 0, 0 | drum-flat | 0 |
| R31-P077 | `AD-R19_DRUM_L_S2:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P078 | `AD-R19_DRUM_R_S2:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P079 | `AD-R19_GEAR_MOTOR_S2:1/MOTOR_20T` | motor | 22.00 × 22.00 × 2.00 | 1, 0, 0 | R31-P075 | 0 |
| R31-P080 | `AD-R19_GEAR_DRUM_S2:1/DRUM_60T` | gear | 62.00 × 62.00 × 3.88 | 1, 0, 0 | drum-flat | 0 |
| R31-P081 | `AD-R19_DRUM_L_S3:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P082 | `AD-R19_DRUM_R_S3:1/Keyed_drum_16mm` | drum | 16.00 × 16.00 × 1.50 | 1, 0, 0 | R31-P073 | 0 |
| R31-P083 | `AD-R19_GEAR_MOTOR_S3:1/MOTOR_20T` | motor | 22.00 × 22.00 × 2.00 | 1, 0, 0 | R31-P075 | 0 |
| R31-P084 | `AD-R19_GEAR_DRUM_S3:1/DRUM_60T` | gear | 62.00 × 62.00 × 3.88 | 1, 0, 0 | drum-flat | 0 |
| R31-P085 | `AD-R20_GEAR_IDLER_S1:1/IDLER_24T` | idler | 26.00 × 26.00 × 2.50 | 1, 0, 0 | R31-P085_face_up | 0 |
| R31-P086 | `AD-R20_GEAR_IDLER_S2:1/IDLER_24T` | idler | 26.00 × 26.00 × 2.50 | 1, 0, 0 | R31-P085_face_up | 0 |
| R31-P087 | `AD-R20_GEAR_IDLER_S3:1/IDLER_24T` | idler | 26.00 × 26.00 × 2.50 | 1, 0, 0 | R31-P085_face_up | 0 |
| R31-P088 | `AD-R26_INDEX_HUB_S1:1/Index_hub_with_keyed_magnet_well` | index | 20.00 × 20.00 × 6.25 | 1, 0, 0 | R31-P088 | 0 |
| R31-P089 | `AD-R26_INDEX_HUB_S2:1/Index_hub_with_keyed_magnet_well` | index | 20.00 × 20.00 × 6.25 | 1, 0, 0 | R31-P088 | 0 |
| R31-P090 | `AD-R26_INDEX_HUB_S3:1/Index_hub_with_keyed_magnet_well` | index | 20.00 × 20.00 × 6.25 | 1, 0, 0 | R31-P088 | 0 |
| R31-P091 | `AD-R30A14_FRONT_L:1/FRONT_L` | cover | 180.70 × 95.80 × 4.00 | 0, 0, 1 | R31-P091 | 0 |
| R31-P092 | `AD-R30A14_REAR_L:1/REAR_L` | cover | 180.70 × 85.30 × 4.00 | 0, 0, 1 | R31-P092 | 0 |
| R31-P093 | `AD-R30A14_REAR_R:1/REAR_R` | cover | 180.70 × 85.30 × 4.00 | 0, 0, 1 | R31-P093 | 0 |
| R31-P094 | `AD-R30A15_MIC_KEEPER:1/MIC_KEEPER` | mic | 24.00 × 19.00 × 4.90 | 0, -1, 0 | R31-P094 | 0 |
| R31-P095 | `AD-R30A16_HALL_KEEPER_S1:1/HALL_KEEPER_S1` | hall | 28.00 × 17.00 × 2.50 | 1, 0, 0 | R31-P095 | 0 |
| R31-P096 | `AD-R30A16_HALL_KEEPER_S2:1/HALL_KEEPER_S2` | hall | 28.00 × 17.00 × 2.50 | 1, 0, 0 | R31-P095 | 0 |
| R31-P097 | `AD-R30A16_HALL_KEEPER_S3:1/HALL_KEEPER_S3` | hall | 28.00 × 17.00 × 2.50 | 1, 0, 0 | R31-P095 | 0 |
| R31-P098 | `AD-R30A21_DRIVER_CARRIER_S1:1/DRIVER_CARRIER_S1` | driver | 40.00 × 39.00 × 7.60 | 0, 0, 1 | R31-P098 | 0 |
| R31-P099 | `AD-R30A21_DRIVER_CARRIER_S2:1/DRIVER_CARRIER_S2` | driver | 40.00 × 39.00 × 7.60 | 0, 0, 1 | R31-P098 | 0 |
| R31-P100 | `AD-R30A21_DRIVER_CARRIER_S3:1/DRIVER_CARRIER_S3` | driver | 40.00 × 39.00 × 7.60 | 0, 0, 1 | R31-P098 | 0 |
| R31-P101 | `AD-R30A25_READER_FRAME_S1:1/READER_FRAME_S1` | reader | 46.00 × 65.00 × 3.00 | 0, 1, 0 | R31-P101 | 0 |
| R31-P102 | `AD-R30A25_READER_FRAME_S2:1/READER_FRAME_S2` | reader | 46.00 × 65.00 × 3.00 | 0, 1, 0 | R31-P101 | 0 |
| R31-P103 | `AD-R30A25_READER_FRAME_S3:1/READER_FRAME_S3` | reader | 46.00 × 65.00 × 3.00 | 0, 1, 0 | R31-P101 | 0 |
| R31-P104 | `AD-R30A29_FRONT_R:1/FRONT_R` | cover | 180.70 × 95.80 × 4.00 | 0, 0, 1 | R31-P104 | 0 |
| R31-P105 | `AD-R30A34_BASE_L:1/BASE_L` | base | 182.90 × 181.60 × 68.00 | 0, 0, 1 | base-L | 0 |
| R31-P106 | `AD-R30A34_BASE_R:1/BASE_R` | base | 180.70 × 181.60 × 68.00 | 0, 0, 1 | base-R | 0 |
| R31-P117 | `AD-R31_CONTROL_BEAM_1:1/CONTROL_BEAM_1` | beam | 149.90 × 17.00 × 11.80 | 0, 0, 1 | R31-P117 | 0 |
| R31-P118 | `AD-R31_CONTROL_BEAM_2:1/CONTROL_BEAM_2` | beam | 175.90 × 17.00 × 11.80 | 0, 0, 1 | control-beam-2 | 0 |
| R31-P119 | `AD-R31_CONTROL_BEAM_GLUE_SPLICE:1/CONTROL_BEAM_GLUE_SPLICE` | splice | 30.00 × 17.00 × 3.00 | 0, 0, 1 | R31-P119 | 0 |
| R31-P120 | `AD-R31_FLIP_LEFT_PLATE_1:1/FLIP_LEFT_PLATE_1` | flipleft | 48.00 × 142.00 × 3.80 | 1, 0, 0 | R31-P120 | 0 |
| R31-P121 | `AD-R31_FLIP_RIGHT_COLUMN_1:1/FLIP_RIGHT_COLUMN_1` | flipright | 20.00 × 142.00 × 3.85 | 1, 0, 0 | R31-P121 | 0 |
| R31-P122 | `AD-R31_FLIP_BOTTOM_BEAM_1:1/FLIP_BOTTOM_BEAM_1` | flipbottom | 82.70 × 20.00 × 5.00 | 0, 0, 1 | R31-P122 | 0 |
| R31-P123 | `AD-R31_FLIP_TOP_BEAM_1:1/FLIP_TOP_BEAM_1` | fliptop | 98.00 × 11.40 × 15.00 | 0, 0, -1 | R31-P123 | 0 |
| R31-P124 | `AD-R31_HALL_SHELF_1:1/HALL_SHELF_1` | shelf | 12.19 × 16.50 × 2.93 | 0, 0, 1 | R31-P124 | 0 |
| R31-P125 | `AD-R31_FLIP_LEFT_PLATE_2:1/FLIP_LEFT_PLATE_2` | flipleft | 48.00 × 142.00 × 3.80 | 1, 0, 0 | R31-P120 | 0 |
| R31-P126 | `AD-R31_FLIP_RIGHT_COLUMN_2:1/FLIP_RIGHT_COLUMN_2` | flipright | 20.00 × 142.00 × 3.85 | 1, 0, 0 | R31-P121 | 0 |
| R31-P127 | `AD-R31_FLIP_BOTTOM_BEAM_2:1/FLIP_BOTTOM_BEAM_2` | flipbottom | 82.70 × 20.00 × 5.00 | 0, 0, 1 | R31-P122 | 0 |
| R31-P128 | `AD-R31_FLIP_TOP_BEAM_2:1/FLIP_TOP_BEAM_2` | fliptop | 98.00 × 11.40 × 15.00 | 0, 0, -1 | R31-P123 | 0 |
| R31-P129 | `AD-R31_HALL_SHELF_2:1/HALL_SHELF_2` | shelf | 12.19 × 16.50 × 2.93 | 0, 0, 1 | R31-P124 | 0 |
| R31-P130 | `AD-R31_FLIP_LEFT_PLATE_3:1/FLIP_LEFT_PLATE_3` | flipleft | 48.00 × 142.00 × 3.80 | 1, 0, 0 | R31-P120 | 0 |
| R31-P131 | `AD-R31_FLIP_RIGHT_COLUMN_3:1/FLIP_RIGHT_COLUMN_3` | flipright | 20.00 × 142.00 × 3.85 | 1, 0, 0 | R31-P121 | 0 |
| R31-P132 | `AD-R31_FLIP_BOTTOM_BEAM_3:1/FLIP_BOTTOM_BEAM_3` | flipbottom | 82.70 × 20.00 × 5.00 | 0, 0, 1 | R31-P122 | 0 |
| R31-P133 | `AD-R31_FLIP_TOP_BEAM_3:1/FLIP_TOP_BEAM_3` | fliptop | 98.00 × 11.40 × 15.00 | 0, 0, -1 | R31-P123 | 0 |
| R31-P134 | `AD-R31_HALL_SHELF_3:1/HALL_SHELF_3` | shelf | 12.19 × 16.50 × 2.93 | 0, 0, 1 | R31-P124 | 0 |
| R31-P135 | `AD-R31_NFC_GUIDE_1:1/NFC_GUIDE_1` | nfcguide | 38.00 × 69.00 × 8.00 | 0, -1, 0 | R31-P135 | 0 |
| R31-P136 | `AD-R31_NFC_FRONT_PLATE_1:1/NFC_FRONT_PLATE_1` | nfcfront | 38.00 × 41.00 × 2.00 | 0, 1, 0 | R31-P136 | 0 |
| R31-P137 | `AD-R31_NFC_CARD_1:1/NFC_CARD_1` | nfccard | 32.00 × 60.00 × 3.00 | 0, 1, 0 | R31-P137 | 0 |
| R31-P138 | `AD-R31_NFC_GUIDE_2:1/NFC_GUIDE_2` | nfcguide | 38.00 × 69.00 × 8.00 | 0, -1, 0 | R31-P135 | 0 |
| R31-P139 | `AD-R31_NFC_FRONT_PLATE_2:1/NFC_FRONT_PLATE_2` | nfcfront | 38.00 × 41.00 × 2.00 | 0, 1, 0 | R31-P136 | 0 |
| R31-P140 | `AD-R31_NFC_CARD_2:1/NFC_CARD_2` | nfccard | 32.00 × 60.00 × 3.00 | 0, 1, 0 | R31-P137 | 0 |
| R31-P141 | `AD-R31_NFC_GUIDE_3:1/NFC_GUIDE_3` | nfcguide | 38.00 × 69.00 × 8.00 | 0, -1, 0 | R31-P135 | 0 |
| R31-P142 | `AD-R31_NFC_FRONT_PLATE_3:1/NFC_FRONT_PLATE_3` | nfcfront | 38.00 × 41.00 × 2.00 | 0, 1, 0 | R31-P136 | 0 |
| R31-P143 | `AD-R31_NFC_CARD_3:1/NFC_CARD_3` | nfccard | 32.00 × 60.00 × 3.00 | 0, 1, 0 | R31-P137 | 0 |

底座装配：两半平放在同一平面，中缝两个 6 mm 宽、2.2 mm 外伸的底缘凸点进入开边缺口，标称两侧各 0.2 mm 让位、端面 0.25 mm 让位；定位后粘接一条中缝。底板、侧壁、PCB 支柱和按钮立柱一体打印，原底部拼板删除。实际胶种、收缩及配合仍需实测。

A09 删除 Master 垫高台；右控制梁重新切片 20.0 g、支撑路径零。其余 132 个打印实体沿用未变几何证据。
