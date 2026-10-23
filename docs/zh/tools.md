# 硬件工具

> v0.1.0 校正：ERC 已清零；`verify` 因两条保留的 USB 丝印边缘警告退出 1。根目录线宽策略包含 179 条按实际几何约束的局部分支/引出，其中 34 条既有接地短线在提升版本时补充审计；见 [审计](../../releases/v0.1.0/ground-escape-audit.json)。该记录补全提升时的检查元数据，PCB 铜层未变。

[English](../../tools/README.md) · [安装](getting-started.md) · [Agent 入口](agents.md)

工具按自身位置寻找仓库，可从任意目录调用 hw.py 的路径。公共运行环境为 Python 3.11+；标准库命令不依赖 KiCad 或表格生成包。

| 命令 | 输入输出 | 写入 |
|---|---|---|
| `python3 tools/hw.py status --json` | v1：版本、模块、阻塞项、路径、证据时效和数值 | 无 |
| `python3 tools/hw.py check` | 链接、翻译、BOM、资料哈希、摘要和证据一致性 | 无 |
| `python3 tools/hw.py bom` | 英文主数据 + ID 中文翻译 → 两份 CSV/XLSX | bom/ 输出 |
| `python3 tools/hw.py bom --check` | BOM 输出及输入/资料完整性 | 无 |
| `python3 tools/hw.py docs` | 项目与验证记录 → 双语状态页、README 状态块 | 生成区段 |
| `python3 tools/hw.py docs --check` | 生成文档漂移 | 无 |
| `python3 tools/hw.py verify --json` | 原生 ERC/DRC、尺寸与引脚检查，输出 JSON | 仅临时报告 |
| `python3 tools/hw.py verify --record` | 同上，附绑定证据 | 当前验证 JSON |

退出码：0 成功，1 有实际问题或漂移，2 命令/工具故障。status 是信息读取，即使硬件未完成也返回 0。当前 verify 因两条已接受 USB 丝印警告返回 1；ERC 已清零。check 在如实记录这些问题时可以通过。

## 证据约定

JSON 带 `schema_version: 1`，`evidence.freshness` 为 current、stale、damaged 或 missing。输入哈希包含设计文件、项目封装、引脚意图与验证器代码；约束改变使记录失效。输出哈希绑定原生报告。source_commit 提供来源，文件哈希确定本次检查的实际字节，包括未提交修改。

verify 核对 KiCad 版本，执行 ERC、含原理图一致性的 DRC，再由匹配的 pcbnew 检查几何。运行中输入改变或报告缺失时拒绝新记录。不填铜、不保存设计、不豁免问题、不认证实物；报告中的忽略类别仍需审阅。环境变量 KICAD_CLI/KICAD_PYTHON 可覆盖工具发现；升级 10.0.6 版本需审阅依赖和证据变化。

## 当前按丝印装配的 BOM

`python3 tools/bom_versions.py` 生成分版本 JSON/CSV/Markdown；加 `--check` 只读检查原生 CAD、封装族、冻结基线和生成结果漂移。[装配入口](../../bom/INDEX.zh-CN.md)。不要手改生成表或把旧目录编号当成丝印位号。

`tools/bom_workbooks.mjs` 通过随 Codex 提供的 `@oai/artifact-tool` Node 包生成两份双语 Excel。在可解析该包的环境运行 `node tools/bom_workbooks.mjs /仓库绝对路径`。每个工作表预览保存在忽略目录 `.local/bom-review/`，需目视检查，特别是高亮 C23。脚本不改 CAD 或原始订单。本机已有配套运行环境，无需下载新依赖；JSON/CSV 的可移植检查仅使用 Python 标准库。

第一列为实际位号，板名用于区分重名；拟装、DNP、板上结构、板外配件和按型号汇总的采购各有明确范围。未知实收留空；未显式分配库存前，P2 不扣减 P1 订单。

## 历史目录导出与 CI

在虚拟环境安装 tools/requirements.txt，生成依赖仅 openpyxl 3.1.5。CSV/XLSX 使用相同规范行；价格为数字或缺失，公式计算单价与分摊成本。简单缓存便于预览，Excel 打开时重算。检查比较单元格含义，不要求 ZIP 时间戳相同。

执行 `python3 -m unittest discover -s tools/tests` 与 `python3 tools/hw.py check`。CI 在 PR、main 推送和手动触发时运行，核对数据、链接、翻译对应、生成漂移和证据，不安装 KiCad 或执行电气检查；原生检查在本地完成。CI 不推送内容、不使用个人 token。

acquire_references.py 是显式下载工具，按现有清单重试并保留成功文件与来源。只有需要刷新资料时运行，普通检查不会下载。历史一次性脚本保存在本地忽略区域，不是团队受支持流程。

原生几何验证还按 `pcb/routing-policy.json` 检查实际线宽，以及 179 段明确记录的局部分支/引出的准确几何，避免间距 DRC 通过就误接收窄电源布线。

DRC 摘要区分活动问题和逐项忽略；完整原生报告保留被忽略的项目与注释。KiCad `--severity-all` 可能因已批准的忽略项仍返回 5，记录保留真实退出码，不伪报为 0。

`verify --record` 同时运行 Hall 探头的 ERC、DRC/一致性及独立的八焊盘、12×18mm、两层、线宽检查。结果写入 `validation/verification.json` 的 `hall_probe` 字段，原生报告为 `hall_probe_*.json`；探头有问题时整体硬件检查不能通过。

Historical catalog inputs and exports are retained under `archive/`; `repository_paths.py` resolves their immutable source locations. `hw.py bom` now generates the current PCB-reference tables. Rebuild Excel with `bom_workbooks.mjs`. The archive manifest verifies retained bytes; navigable archive pages have rebased links, and original pages retain their historical context. / 旧表和原始证据归档保留；现行 BOM 按实板丝印生成。

规格视图的公式与样式由 Artifact Tool 写入；`bom_outline.py` 只添加 Excel 原生行分组属性，并核对单元格内容未变。每组主行放在明细上方、默认收起，分组结果与原 CAD 数量自动对账。
