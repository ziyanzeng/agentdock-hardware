# 团队协作指南

> 当前采用 v0.1.0 LDO 设计基线。版本标签记录可回溯的设计，不等于制板批准或实测通过；ERC 已清零，严格检查仍因两条已接受 USB 丝印警告退出 1。采购目录为旧快照，新版按位号装配表见 [当前 BOM](../../bom/assembly-v0.1.0.zh-CN.md)。

[English](../../CONTRIBUTING.md) · [首页](README.md) · [任务](https://github.com/ziyanzeng/agentdock-hardware/issues)

## 选择与认领

先读[状态](STATUS.md)，再使用已有 Issue，或创建选型、设计变更、验证记录 Issue。写清模块、范围、所需证据与预期结果。有权限可自行认领，否则在 Issue 中请求分配。文档作者不自动等于负责人。

标签使用 `area:*`、`type:*`、`priority:*`。P0 阻塞当前设计/验证里程碑，P1 支持完成。三个里程碑为 Bench Validation、Design Completion、Fabrication Review。不虚构截止时间，也不因“已有文件”就关闭任务。

## 独立改动

```bash
git switch main
git pull --ff-only
git switch -c hw/short-description
python3 tools/hw.py status
```

同时编辑同一原理图或 PCB 前在 Issue 中协调。一次提交处理一个完整改动。结合 KiCad 差异和导出图审阅；网络或几何冲突不能仅接受文本合并。外部修改前保存并关闭 GUI，修改后重新加载。

## 更新对应数据源

- 电路：电气含义改变时，同步原生文件、引脚意图和两种语言的接口说明。
- 元件：先同步当前按位号装配表与原生字段，下单前核对当前单套采购清单与实时供货。修改 `bom/catalog.json` 与 `bom/zh-CN.json` 对应 ID；未知价格保持 null。安装文档指定依赖后运行 `python3 tools/hw.py bom`。
- 资料：保留来源、适用范围、获取结果和 SHA-256。候选资料不构成选型确认。
- 状态：修改 `project.json` 的模块、阻塞项及 Issue 链接，再运行 `python3 tools/hw.py docs`。
- 测试：记录软硬件版本、操作人、接线仪器、限制、实测值和证据；计划中的测试仍为待完成。
- 文档：按[翻译对应表](../translations.json)在同一改动同步英文和中文。

## 提交 PR 前

- [ ] 关联 Issue，说明结果或设计变化。
- [ ] 涉及时附原理图/PCB 或机械审阅输出。
- [ ] 执行 `python3 tools/hw.py check` 与 `python3 -m unittest discover -s tools/tests`。
- [ ] 电气修改后执行 `python3 tools/hw.py verify --record`，再生成状态页；成功和失败结果都如实提供。
- [ ] 说明固件、采购及机械影响，并同步双语。
- [ ] 检查暂存文件，排除编辑器备份、临时输出和凭证。

CI 检查仓库一致性，不批准电气发布。当前 ERC 已清零；两条已接受的 USB 丝印边缘警告保留，严格 `verify` 返回 1，不能为绿灯隐藏问题。

## 审阅与合并

团队改动使用分支和 PR。电气、机械变更请适当的队友审阅；工具报告不能替代独立审阅者。处理意见、更新证据，并在维护者权限范围内合并。GitHub 上传使用 SSH；agent 推送需要用户明确授权。

## 发布边界

v0.1.0 为维护者已选的 LDO 设计基线。版本标签记录可回溯的设计状态，不认证实物或制造条件。制造需完成全部电路与完整料号、叠层/电流/阻抗条件、独立引脚与机械审阅和验证记录。前提未闭合时，不生成制造包或标记为已批准制造。[装配验证流程](assembly-validation.md)定义应收集的证据。

## 工作记录

每次硬件工作后，在自己的 notebooks 子目录更新日期、目标、决定、计算、完成情况、证据与下一步。使用英文及对应中文条目，登记翻译映射。回溯补录同时写事件日期与实际记录日期；更正追加日期和原因。参见[记录规则](../../notebooks/README.zh-CN.md)。
