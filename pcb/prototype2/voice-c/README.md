# voice-c

Analog daughterboard with the same control interface, MAX9814 AGC preamplifier, two-stage TLV9062 low-pass filter, and an offboard electret microphone.

Open `voice-c.kicad_pro` in KiCad 10.0.6. Native schematic and PCB are routed; project-scoped ERC/DRC evidence is under `validation/prototype2/voice-c/`. These checks do not demonstrate acoustic performance or physical assembly acceptance.

- [Board BOM](../../../bom/prototype2/voice-c.md)
- [Engineering review](../../../docs/prototype2/engineering.md)
- [Procurement observations](../../../bom/prototype2/procurement.json)

Assembly: fit the on-board switches OR the remote switch connection, never both. Remote headers are DNP. Connect A or C only while power is off. Installed library models are reviewed dimensional aids; the DMM model is explicitly a maximum body envelope.

中文：原理图及布线已建立；检查结果按本板独立记录，实物装配、收音和热测试尚未执行。DNP 线接按钮与板载按钮二选一；A/C 仅断电替换。
