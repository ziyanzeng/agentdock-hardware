# Fusion recovery snapshots / Fusion恢复档案

Preserved before application recovery on 2026-10-26. Original BACKUP bytes are stored with an F3D extension; cloud cache F3D/F3Z files are also retained. [Registry](registry.json) maps every original path/name/time to its content hash and stored file. Exact byte duplicates share one file. These are disk snapshots, not accepted revisions; CRC/hash checks do not replace Fusion reopening. No source recovery files were changed. Unsaved RAM newer than these snapshots cannot be claimed preserved.

应用恢复前复制的磁盘档案。原BACKUP改扩展名为F3D，内容字节保持不变；同时保留本机云缓存原生文件。台账记录原路径、名称、时间和SHA-256，完全相同字节共用一个文件。仅验证字节与ZIP完整性，尚不代表Fusion能逐个打开，不能声称涵盖自动保存之后仍仅存在内存中的编辑。原缓存未修改。

[Autodesk manual recovery guidance](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Unable-to-open-a-file-after-crash-in-Fusion-360.html) applies to designs without linked components; linked designs need their dependencies.
