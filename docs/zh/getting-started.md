# 快速开始

[English](../getting-started.md) · [首页](README.md)

## 不安装 CAD 也能审阅

按首页用 SSH 克隆。Python 3.11+ 即可运行状态、一致性和回归检查。先看[状态](STATUS.md)、[原理图 PDF](../../validation/agentslot_g431_schematic.pdf)、[PCB PDF](../../validation/PCB_LAYOUT_R1.pdf)及[BOM](bom.md)。

```bash
python3 tools/hw.py status --json
python3 tools/hw.py check
python3 -m unittest discover -s tools/tests
```

## 打开设计

安装 **KiCad 10.0.6** 及符号、封装、3D 标准库。用项目管理器打开 `pcb/agentslot_g431.kicad_pro`，再进入原理图与 PCB。保留原 basename 以维持关联。J2 直接引用标准 `Connector_USB` 库中的 CAD-assignment USB4085 封装，无需定制 USB 库；标准模型使用 `${KICAD10_3DMODEL_DIR}`。

检查点：一张 A2 原理图、50 × 100 mm 四层板、44 个封装（含四个暂定孔）。标准 3D 模型缺失表示库安装不全；整机外壳本就尚未在此完成。

编辑前阅读[接口约定](interfaces.md)并在 Issue 协调文件。外部修改前保存并关闭旧编辑器，从新路径重新打开；不要用仍打开的旧根目录工程覆盖迁移后的项目。

## 生成 BOM

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r tools/requirements.txt
python3 tools/hw.py bom
python3 tools/hw.py bom --check
```

Windows 使用 `.venv\Scripts\activate` 激活，随后相同 Python 命令即可。不依赖 Codex、本机软链接或云服务。修改主数据 catalog.json，而非 Excel 输出。

## 刷新电气证据

保存设计后运行 `python3 tools/hw.py verify --record`。`KICAD_CLI` 和 `KICAD_PYTHON` 可指定 CLI 与有匹配 pcbnew 的解释器；自动识别标准 Mac 安装，其余系统未在 PATH 时显式设置。当前 ERC 问题使命令返回 1，但完整检查结果仍会记录。工具故障返回 2，保留旧记录。

随后运行 `python3 tools/hw.py docs` 与 `python3 tools/hw.py check`。[工具约定](tools.md)说明输出与失败行为。验证不重新填铜或保存 PCB，也不自动批准制造。
