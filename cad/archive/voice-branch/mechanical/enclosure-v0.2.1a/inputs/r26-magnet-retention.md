# R26 — Fastened magnet retainer / 磁铁紧固与定向固定

Status: scoped nominal geometry checks passed; physical qualification and complete product-model acceptance remain open. Parent: R25. Requirements: AD-MR-MOT-04, AD-MR-CFG-03. No electrical CAD, BOM, procurement or magnet position change.

## English canonical

Each index hub gains a removable **curved sector cap**, outer radius10.8 mm, inner radius8 mm and axial width5.65 mm. A front-facing M2 countersunk screw fixes the cap to a captive nut. The proposed screw is Wurth 40242 6 M2x6, reusing the unmodified factory source downloaded for R19. Its captive M2 nut uses the existing Wurth 030092 dimension-derived representation (AF4, height1.6, simplified thread); this is not factory nut CAD. All hardware remains proposed and unpurchased. The carrier and cap remain inside radius10.8 about the drum axis. Their maximumX109.15 leaves a nominal0.2 mm gap to the Hall carriage atX109.35 (slot1; add120/240 toX for slots2/3).

The new nominal well is diameter3.4 mm around the unchanged diameter3 x2.5 mm manufacturer magnet, with0.2 mm radial fill allowance and0.2 mm underfill. Two connected tangential resin keys provide form-locking between the cured fill and hub. The printed cap prevents axial loss of the magnet if the adhesive releases. The round magnet still depends on a qualified adhesive bond to prevent pole rotation; cap capture alone cannot establish magnetic orientation. A relieved cap underside starts atZ114.85 over the magnet, leaving0.42071433 mm nominal axial clearance. The well's thinnest outer sidewall is0.6 mm; print tolerance and strength remain unqualified.

Slot1 screw head is(X106.45,Y118.6,Z111.3), axis+Y. Nut lies alongY121.65..123.25 with a1.9 mm long AF4.2 capture pocket and an upward loading channel. The cap has matching nut relief but retains a closed cover above the loading channel. The screw clearance ends atY124.75, giving nominal0.55 mm separation from the well's front extremityY125.3. Keep glue out of this thin barrier and qualify its printing. Head counterbore is open to the front for extraction and driver access. Original index-shaft clamp geometry is retained.

The assembly sequence is: load the nut from+Z; identify and fixture the magnet, apply target fill and cure with the cap removed; fit cap and screw. For access after assembly, move the drum to the90-degree service index (six page pitches,270-degree motor motion at3:1). In that pose, screw extraction/driver access points down; cap removal, pre-potting magnet insertion and nut removal point forward. Remove the cap before extracting the nut. Geometry checks cover this pose; reaching it by a complete working flip sequence and access with all cables installed remain open. The initial rectangular design's failed static/rotation results and the intermediate access corrections are retained under superseded-progress.

The target resin solid is a geometric fill volume, not a vendor component or a qualified material. LOCTITE EA3430 is a candidate only: its TDS describes a room-temperature two-part epoxy and gives a58 C glass-transition temperature, but does not qualify this school's unknown PLA/PETG-type filament. Select material only after identifying the actual polymer and measuring the enclosure's heat. Evaluate bonding on coupons of the actual print and nickel-coated magnet, including peel/rotation and elevated-temperature retention. Keep resin out of the nut channel, screw bore and removable cap seating surface; cure with a polarity fixture before fitting the cap. The cap must remain removable.

At drum home, identify the magnet's south pole physically and point it toward+X, toward the Hall package's marked face. TI DRV5023-Q1 section7.3.1 defines this direction as positive field. Fit all actual metal hardware before checking operate/release margins and repeatable homing; nominal STEP solids cannot predict field distortion, residual magnetism or adhesive performance. Preserve the unresolved manufacturer N35 versus distributor N35SH grade discrepancy.

Validation scope: reopen the archive; compare all screw source solids in both Boolean directions; verify connected printed bodies and unchanged magnet/Hall distance; check static cross-component intersections; sample screw/cap/nut/magnet access at the90-degree service index; sample the three output/index stacks through360 degrees at5-degree increments against fixed geometry. Independently moving motor/idler gears and freely pivoting leaves are excluded from that shaft test. Neither finite sampling nor static CAD establishes continuous clearance, full leaf release, physical fit, clamp force, magnetic operation or service with cables installed.

## 中文完整对应

每个归零盘增加可拆的**弧形压盖**，外半径10.8 mm、内半径8 mm、沿轴宽5.65 mm。从前方向+Y装入的M2沉头螺钉与防转螺母固定压盖。螺钉候选为伍尔特40242 6 M2x6，复用R19已下载且不修改的原厂STEP；螺母沿用按伍尔特030092尺寸建立的参考件（对边4、厚1.6、简化螺纹），不是原厂螺母CAD。五金均未采购。归零盘和盖均限制在转鼓轴周围半径10.8内；第一槽最外侧X109.15与Hall滑座X109.35有标称0.2 mm间隙，第二/三槽X增加120/240。

磁铁窝标称直径3.4 mm，磁铁保持原厂直径3、厚2.5 mm，侧向和底部各预留0.2 mm胶层。两个连通切向键槽使固化胶体与归零盘形成几何防转。压盖用于胶失效时防止磁铁沿轴向掉出；圆磁铁的磁极定向仍依赖经过验证的胶接，不能用防脱代替磁极锁定。盖在磁铁上方的避让底面Z114.85，与磁铁顶面标称间距0.42071433 mm。磁铁窝最薄外侧壁0.6 mm，打印公差和强度未验证。

第一槽螺钉头(X106.45,Y118.6,Z111.3)，轴向+Y。螺母沿Y121.65..123.25，窝对边4.2、沿Y长1.9，带向上装入通道；盖内有对应螺母避让，上方仍封闭。螺钉通孔到Y124.75，距磁铁窝最前端Y125.3标称0.55 mm，应防止胶穿越并验证该薄壁打印。沉头入口向前打通，便于螺钉和工具进入。原轴夹紧件保留。

装配次序：从+Z装螺母；实物辨极并夹持磁铁、填胶，在盖未装时固化；随后装盖和螺钉。装好后维护时，转鼓定位到90度（六页、3:1传动对应电机270度）；该位置螺钉/螺丝刀向下取出，盖、胶固前的磁铁和螺母向前取出，先拆盖再取螺母。CAD检查覆盖这个维护姿态，但完整翻片运动达到该位置、全部线束装入后的操作仍未闭合。最初矩形方案及中间修正的失败证据保留在superseded-progress。

胶体实体仅表示填充目标体积，不是已选型原厂组件或合格材料。LOCTITE EA3430只作为候选：原厂TDS说明室温双组分固化、玻璃转化温度58°C，但未验证学校实际耗材。必须先确认具体聚合物并测量外壳温升，再用实际打印件和镀镍磁铁试片验证胶接、抗转和热保持能力。胶不得进入螺母槽、螺孔或可拆盖座面，使用辨极定位夹具保持到固化，然后装盖；盖保持可拆。

转鼓归零时，实物辨认磁铁南极并朝+X、朝Hall标记面。TI DRV5023-Q1第7.3.1节把此方向定义为正磁场。全部实际金属紧固件装入后再验证触发/释放余量和重复回零；标称STEP不预测磁场畸变、剩磁或胶性能。原厂N35和销售页N35SH的牌号差异继续保留待核实。

验证范围：重开归档；双向布尔差核对螺钉来源；打印实体连通；磁铁与Hall间距；静态跨组件交叠；90度维护位螺钉、盖、螺母和磁铁装入路径；三套输出轴/归零盘每5度对固定件的旋转抽样。该轴系试验排除独立运动的电机/惰轮齿轮和自由翻片。有限抽样和静态CAD不代表连续净空、完整翻片释放、实物配合、夹紧力、磁性或带线束维护验收。


## Reopened verification / 重开核验

The final archive contains21 new/modified bodies against2719 others. There are no reported new-to-rest or cross-component intersections above0.005 mm³ and no Boolean errors. Six printed hub/cap bodies are each one connected solid. The9 screw solids match their factory source in both Boolean directions with zero residual volume. The three Hall gaps remain1.7 mm; all72 leaves and three4 mm reading gaps remain.

All72 sampled whole-stack rotation poses and285 access/tool samples pass. Twelve nominal stop/contact probes pass (head seat, magnet top stop, nut axial seat, keyed fill). Source-internal screw overlaps are retained; they are not assembly collisions. This is scoped geometric evidence, not a torque, continuous-motion, magnetic, fatigue or print qualification result.

最终重开档案中，21个新增/修改实体对其余2719个实体、以及新增组件相互之间，没有超过0.005 mm³的交叠，无布尔错误。六个打印归零盘/压盖各为单一连通实体。九个螺钉来源实体双向差集残余均为零。三处Hall间距仍为1.7 mm，保留72片和三处4 mm翻牌下缘间距。

72个整套轴系旋转抽样、285项装入/工具抽样、12项标称挡止探测（头部座面、磁铁上限位、螺母轴向座面、胶固键）均通过。保留螺钉来源自带实体内部交叠，不将其误报为装配碰撞。这是指定范围几何证据，不代表扭矩、连续运动、磁性、寿命或打印合格。

## Evidence / 证据

- [TI DRV5023-Q1 RevG](https://www.ti.com/lit/ds/symlink/drv5023-q1.pdf), section7.3.1.
- [Henkel EA3430 TDS](https://datasheets.tdx.henkel.com/LOCTITE-EA-3430-en_GL.pdf), October2014, candidate only.
- [Integration](../cad/fusion/r26-integration.json), [reopened QA](../cad/fusion/r26-reopen-qa.json).
- [Closed detail](../cad/fusion/R26_magnet_closed.png), [cap removed](../cad/fusion/R26_magnet_open.png).
