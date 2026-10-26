# R24 — Reader reserve correction / 读卡板预留纠正

Status: provisional spatial review. Parent:R23. Requirement:AD-MR-NFC-04. No electrical CAD/BOM, card/tag or mechanism change.

## English canonical

The existing40×47 mm reader reserve disagreed with the selected HiLetgo B07VLDSYRW seller dimensions40×60 mm recorded in `docs/remote-sensors.md:92`. Three reserves are corrected to40×60 mm at X40..80/160..200/280..320,Y90..94,Z6..66. The upper edge stays fixed; the reserve extends13 mm downward. Inherited4 mm depth remains unmeasured and does not establish actual component height or the connector mating envelope. No mounting holes, supports or antenna geometry have been invented. The previous references remain hidden in the archive.

Reopening the F3D verifies three40×4×60 mm bodies against2722 other visible bodies. No intersection above0.005 mm³ or Boolean error is reported. The corrected reserve has nominal3 mm above the base floorZ3 and2 mm below the lid inner planeZ68. This is not installation/tool/wire clearance acceptance. There remain72 leaves, three4 mm display-to-lid gaps and three12 mm card exposures. R23 MCU source dimensional deviations remain unchanged and open.

Actual reader model, antenna/tag alignment, received-lot dimensions, mounting, mated header and wiring remain open. This correction closes the known wrong height input only; it does not claim exact module CAD or working NFC. See [QA](../cad/fusion/r24-reopen-qa.json), [integration](../cad/fusion/r24-integration.json), [native](../cad/fusion/AgentDock_R24_Reader_Envelope_Review.f3d), [STEP](../cad/fusion/AgentDock_R24_Reader_Envelope_Review.step.gz) and [card/reader view](../cad/fusion/R24_card_reader.png).

## 中文完整对应

旧40×47 mm读卡板预留与项目 `docs/remote-sensors.md:92`记录的已选HiLetgo B07VLDSYRW卖家40×60 mm尺寸不一致。三处改为40×60 mm，位置X40..80/160..200/280..320、Y90..94、Z6..66，上边缘保持，向下扩展13 mm。继承的4 mm深度尚未实测，不能代表真实元件高度或插头配对空间。未虚构安装孔、支撑或天线形状；旧参考仍隐藏保存在档案中。

重开F3D后，三个40×4×60 mm预留体对其余2722个可见实体没有超过0.005 mm³的交叠或布尔错误。相对Z3底板上面有标称3 mm，相对Z68上盖内面有标称2 mm。这不构成装入、工具或排线空间验收。72片翻片、三处4 mm翻片至上盖间隙、三处12 mm卡片外露保持；R23 MCU来源尺寸差异继续开放。

准确读卡板模型、天线/标签对准、到货尺寸、安装方式、排针对接及布线仍未闭合。本次只纠正已知的高度输入错误，不声称取得准确模块CAD或NFC工作验证。证据与文件见上述链接。
