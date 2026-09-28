# BOM 使用说明

[English](../../bom/README.md) · [中文 XLSX](../../bom/BOM.zh-CN.xlsx) · [中文 CSV](../../bom/BOM.zh-CN.csv) · [英文 XLSX](../../bom/BOM.xlsx)

英文 catalog.json 是主数据；按相同 ID 更新 zh-CN.json。C01–C33 是目录编号，不是原理图位号。运行 `python3 tools/hw.py bom` 生成，环境见[快速开始](getting-started.md)。

选型、采购和资料分别记录。confirmed 的确认范围以文字为准，模块已选定不证明连接器方向或几何。partial 表示功能/系列已知但具体选择未完成；pending 也包括工程建议值。

未知价格为 null，表格留空。本次迁移保留原核对日期，没有重新询价。单价为每包价格除以每包数量；分摊成本为使用数量乘单价，不是购买整包的现金支出。已知小计不是完整预算。

用户报告五套电机包已购、共 $15，但到货未核实。设备用三套、两套备用；独立 SOIC 驱动 IC 需单独采购。学校库存仍需确认领用。

资料 ID 对应 PDF/CAD 来源清单。已有资料不证明模块几何；两份表格均包含资料索引和使用说明。不要把生成的 Excel 当作主数据直接修改。
