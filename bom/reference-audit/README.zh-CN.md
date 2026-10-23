# PCB 位号与安装类型核对：2026-10-23

[English](README.md) · [当前 BOM](../INDEX.zh-CN.md) · [机器检查结果](results.json) · [旧编号映射](legacy-id-map.json)

旧 BOM 的 C01–C66 是目录内部编号，不是板上的位号。新的分版本装配表第一列直接使用原生 PCB 位号，第二列注明板名；旧编号仅保留在 JSON 来源字段和映射文件中。

| 问题 | 处理 |
|---|---|
| 旧目录 C23 指外置 HLMP3301 直插灯 | 放在 External，注明经旧主板 J12 连接，不再列作 PCB C23 |
| 实际主板 C23 为 1 µF／最低 16 V／X7R／0805 | 列为 C0805C105K3RACTU，选用件额定 25 V；已在 KiCad 10.0.6 GUI 看到 X94/Y113 mm 的 C23、两个贴片焊盘及对应 Value/MPN/封装 |
| 旧板 D1–D4 的冻结 Value 仍写 LED_0805_TBD | 准确型号列写 LTST-C170KGKT、0805 贴片；外置灯不能替代 |
| LDO 旧资料字段仍指 AP2112/TLV73333 候选 | 新表 U6 指向 LDL1117 资料，保留 SOT-223-3_TabPin2 封装 |
| 部分排针 CAD 文字仍写 TBC 或泛化封装 | 从原生 PCB 获取准确封装，结合采购记录填写准确型号 |
| 旧 P2 导出遗漏四个仅存在于 PCB 的安装孔 | 新表纳入 H1–H4，数量 0；拟装件数仍为 258 |
| 学校候选、旧报收信息可能误当可用库存 | 不增加学校实收，保留候选与记录日期；P2 库存抵扣保持 0 |

覆盖旧版 **126 个位置**（主板 117，三块探头各 3）及新版 **304 个位置**（主板 116、A 79、C 103、mic-a 6）；拟装数量分别为 **113 和 258**，其余是 DNP 或测试点／安装孔。所有拟装位置均有准确型号，并通过独立的预期安装类型和封装族匹配；本范围未发现其他贴片／通孔类型不匹配。

检查原理图与 PCB 的位号、Value、封装、DNP 一致性，检测遗漏／重复位号，保留 348739 全部 10 型号／13 件订单。冻结基线的 46 个文件 SHA-256 全部不变，源哈希记录于 results.json 和每份 BOM.json。未改原生 CAD、Gerber 或提交 ZIP。

特殊情况：U5 eFuse 有散热孔但仍为贴片；数字 MEMS 麦克风有非金属化声孔但仍为贴片；USB4085 本身就是通孔型；C24 为有极性的贴片铝电解，不是径向直插电容。封装族核对不代表重新完成尺寸公差、引脚编号、线束适配、实物功能或到货验收；既有封装审核与原生 CAD 检查证据仍独立保留。

厂商依据：[KEMET C0805C105K3RACTU](https://search.kemet.com/component-documentation/download/specsheet/C0805C105K3RACTU)、[Lite-On LTST-C170KGKT](https://optoelectronics.liteon.com/upload/download/DS22-2000-073/LTST-C170KGKT.pdf)、[Broadcom HLMP-3301](https://www.broadcom.com/products/leds-and-displays/standard-brightness/5mm-t1-three-quarter/hlmp-3301)、[ST LDL1117](https://www.st.com/resource/en/datasheet/ldl1117.pdf)、[GCT USB4085](https://gct.co/files/specs/usb4085-spec.pdf)。既有来源见 [P2 封装审核](https://github.com/ziyanzeng/agentdock-hardware/blob/hw/v0.2.0-voice/components/prototype2/package-review.json)及[旧版资料清单](../../components/reference_manifest.json)。

九月份的装配快照不再作为当前找件入口；订单证据仍截至 10 月 21 日，早期用户报收为 10 月 6 日。本次不声称刷新了 MyECE 状态或完成了实物盘点。


本轮检查包括按丝印映射、型号与封装、原始采购记录和新增分组视图。By Spec 按准确型号＋封装合并，主行公式汇总、明细引用原表数量；DNP 计零，不扣未知库存。归档原文件均有 SHA-256 校验；提交包内旧 Markdown 链接已修复并保留原文，Gerber ZIP、PDF、图片与 CAD 未改。仓库检查通过；实物验收仍待执行。

此分支只维护 v0.1.0 CAD；v0.2.0 的上述统计来自独立开发分支，见版本 BOM 索引。
