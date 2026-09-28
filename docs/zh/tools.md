# 设计核对工具

先刷新原生 ERC/DRC，再使用带 KiCad 10 `pcbnew` 的 Python 运行 `verify_design.py`。它更新 `../reports/final_verification.json`，本身不运行 ERC/DRC，也不代表可投板。历史一次性生成／布线脚本依赖旧中间文件，保留在本机忽略的 `archive/`，不作为当前工作入口。
