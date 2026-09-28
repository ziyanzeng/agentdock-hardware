# Design verification utility

Run `verify_design.py` using a Python environment with KiCad 10 `pcbnew` after refreshing native ERC/DRC. It updates `../reports/final_verification.json`; it does not run ERC/DRC or establish fabrication readiness. Historical one-shot generation/routing scripts are retained locally under ignored `archive/` because they depend on superseded intermediate files.
