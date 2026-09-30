# 参考资料来源

厂家／经销商 PDF 和原始规格文件保留为参考资料，权利仍归原作者。`reference_manifest.json` 保留来源 URL、下载结果及文件校验值；下载失败不等于已保存。

封装和 STEP 来自本机 KiCad 10.0.6 标准库，来源署名为 KiCad Library Contributors。参见[官方库许可](https://www.kicad.org/libraries/license/)及保留的 [KiCad 许可原文](../../components/licenses/KiCad-LICENSE.md)。

J2 直接使用 CAD-assignment 同款标准 `Connector_USB:USB_C_Receptacle_GCT_USB4085` 封装。2026-09-28 按用户要求删除旧 AgentDock 定制库及注册。USB4085-GF-A 已选定，实物检查待完成。标准外形丝印跨越板边，产生两条已记录 DRC 警告；用户于 2026-09-28 明确同意忽略这两条纯丝印警告；已逐项排除并保存注释，全局丝印规则仍启用。

项目本地 `pcb/AgentDock.kicad_sym` 的 DRV5023AJELPGMQ1 符号基于 KiCad DRV5033 图形，按 TI 手册核对 LPG 引脚名、类型和料号。原库归 KiCad Library Contributors，适用已保留的 KiCad 库许可。本库不含 USB 封装。
