# 快速上手

[English](../getting-started.md) · [首页](README.md)

先看 [v0.1.0](../../releases/v0.1.0/README.zh-CN.md)、[易读原理图 PDF](../../releases/v0.1.0/mainboard-readable.pdf)、[PCB 预览](../../releases/v0.1.0/pcb-front.svg)、[装配清单](../../bom/assembly-v0.1.0.zh-CN.md)及[当前状态](STATUS.md)。只读仓库检查只需 Python 3.11+：

```bash
python3 tools/hw.py status --json
python3 tools/hw.py check
python3 -m unittest discover -s tools/tests
```

安装 **KiCad 10.0.6** 及标准库。打开 `pcb/agentslot_g431.kicad_pro`；紧凑审阅用 `pcb/agentslot_g431_readability_improvement.kicad_pro`。应看到 **60×100 mm、四层、117 个封装**。保留旧文件名前缀用于工程关联。易读版是独立原理图，不是第二个 PCB 源；后续修改需维持两图电气等价。

J2 使用作业中的标准 USB4085 封装，标准 3D 库使用 `${KICAD10_3DMODEL_DIR}`。模型缺失表示库设置或器件未建模，不代表外壳完成。编辑前读[接口](interfaces.md)，协调共享文件，并保存关闭旧编辑器。

[BOM 说明](bom.md)区分当前按位号列出的装配清单与历史采购表。先有意核对中英文源数据，再重新导出采购表：

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r tools/requirements.txt
python3 tools/hw.py bom
python3 tools/hw.py bom --check
```

Windows 激活命令为 `.venv\Scripts\activate`。应改目录源数据而不是生成的工作簿；旧采购表并非完整 v0.1.0 订购清单。

改原生设计后保存，运行 `python3 tools/hw.py verify --record`，再运行 `docs`、`check`。`KICAD_CLI`/`KICAD_PYTHON` 可指定 CLI 和匹配的 pcbnew Python。当前严格检查因两条已接受 USB 丝印警告退出 1，ERC、未连线及一致性问题为零；退出 2 表示工具失败。检查不自动铺铜/保存，也不批准制造。
