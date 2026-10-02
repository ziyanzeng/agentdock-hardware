# 2026-09-30 — 制造筛查、PCBWay待审核与两种板交付

[English](2026-09-30-manufacturing-screening-and-pcbway.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-30**，America/Chicago（UTC−05:00）。日期依据：留存供应商记录给出9月30日23:19 UTC／芝加哥18:19送审。它是历史快照，不是10月1日实时状态查询。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Recorded software screening / submitted for audit / no payment or approval**（含义见月度索引）。

## 目标与背景

筛查选定板的制造约束并准备完整TA交付。上传送审、供应商审核、付款、投产是不同事件；当时授权停止在下单付款前。

## 筛查结果与含义

原生设计检查ERC错误、未连线、parity均0，两项USB丝印警告已接受。将课程双层Eagle规则部分保守转译后，主板出现**199项环宽、96项间距、2项丝印**；这不是完全等效Eagle规则，也不是已确认的四层厂家规范，不能因普通DRC通过就忽略。

**式 MFG-1：过孔环宽。** 51个过孔为0.50mm焊盘／0.30mm钻孔，名义径向环宽`(0.50−0.30)/2=0.10mm`，未计制造公差，需规则对齐和厂家审阅。筛查没有修改发布铜线。

## 送审证据

PCBWay编号**W1152797AS3D1**已送审，显示**Subject to audit**；记录明确未checkout、付款或投产。参数为60×100mm、四层、1.6mm FR4、1oz、5/5mil、最小0.3mm钻孔、绿油白字、无铅喷锡。当时报价10块主板：55.93美元加26.55运费，共82.48；不是10套整机，也不改变单套装配BOM。

## 交付与限制

TA包分开包含主板及Hall Gerber／钻孔设计。一套需要一块主板和至少三块同款12×18mm双层Hall探头，制造必须按两种板分别列项。ZIP有探头不代表已经订购，也不证明探头审核；现存资料不能证明单独Hall送审完成。

## 决定与下一步

保留带日期的“待审核”快照，不推断今天结果或宣称批准制造。解决环宽／间距规则适用性，确认各板叠层／数量，补齐v0.1.0物理电气验证。本条只记录边界，不新增下单或投产授权。

## 来源

- [Saved September 30 audit record](../../validation/manufacturing-review/audit-source.txt).
- [Submitted specifications](../../validation/manufacturing-review/submitted-specifications.pdf).
- [TA handoff note](../../validation/manufacturing-review/ta-handoff-source.txt).
- [Original paths and hashes](../../validation/manufacturing-review/provenance.json).
