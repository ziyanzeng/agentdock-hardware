# 原始输入与差异

[English](../references/README.md) · [当前架构](architecture.md) · [设计决定](decisions.md)

- [原始电气规格 DOCX](../references/Hardware%20Electrical%20Specification%20and%20Component%20Breakdown.docx)：Architecture v4 提案，保留原文，不作为现行引脚约定。
- [TS-24BYJ48A-25 图纸](../references/290-028-1_ts-24byj48a-25-pxw.pdf)：用户提供的参考，不能证明所购 ELEGOO 28BYJ-48 套装的尺寸或减速比。

R1 修正了原示例电机 GPIO、含混 USB 映射、通用 SWD 假设、US5881 直接 3.3 V 假设和自动沿用 HSE 器件的做法。具体电源保护、模块线序及机械尺寸仍待确认。现行依据为原生设计、已审阅接口和 BOM，且各自保留明确限制。

厂家 PDF 和库模型见[元件索引](component-index.md)。区分厂家主站、明确标注的镜像和封装级库来源。
