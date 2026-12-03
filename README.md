# TRS-80 Model III Pico MIDI — superseded

Development has moved to the [central TRS-80 Model III MIDI project](https://github.com/royedmund/TRS-80-Model-III-Simple-Midi-Out). The printer-port prototype is retired. Its source, circuit diagrams and example programs remain recoverable in [the last historical revision](https://github.com/royedmund/TRS-80-Model-III-Pico-MIDI/tree/e22c4f99d24a39b28894b3c8286bf4c424d9a1cd).

Use one physical interface for all Model III MIDI applications: RS-232 -> MAX3232 (3.3 V) -> Pico 2 UART1 GP4/GP5 -> native USB OTG MIDI adapter -> sound module.

- [Hardware and firmware build](https://github.com/royedmund/TRS-80-Model-III-Simple-Midi-Out/tree/main/Pico2/OTG)
- [Shared file/live protocol](https://github.com/royedmund/TRS-80-Model-III-Simple-Midi-Out/blob/main/INTERFACE.md)
- [MIDIPLAY](https://github.com/royedmund/TRS-80-Model-III-Simple-Midi-Out/tree/main/MIDIPLAY)
- [MIDITRAK](https://github.com/royedmund/TRS-80-Model-III-Simple-Midi-Out/tree/main/MIDITRAK)

No independent firmware or hardware design is maintained here. No Git history rewrite. The new live-capable v0.4 firmware remains experimental.
