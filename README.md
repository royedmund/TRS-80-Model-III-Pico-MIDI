# TRS-80 Model III Pico MIDI

Experimental external MIDI interface for the TRS-80 Model III printer port and Raspberry Pi Pico 2 (RP2350). Target: 48K Model III, LDOS 5.3.1, FreHD. No internal modification, no MAX3232. MIDI IN and OUT, clock, recording and hardware flow control are design goals.

## Revision 0.1 — hardware planning
- [Bill of materials](hardware/BOM.md) and [CSV](hardware/BOM.csv)
- [Hardware signal plan and bring-up](hardware/INTERFACE.md)
- [Diagnostic link protocol](docs/DIAGNOSTIC.md)

The first milestone is a reliable byte transfer and status-return diagnostic, before MIDI firmware or player migration. The design is provisional; no PCB, compiled UF2, CMD or physical validation yet. Do not connect the prototype to the computer before checking the pin mapping, power rails and strobe/BUSY timing.

Retain the working [RS-232/Nano MIDI project](https://github.com/royedmund/TRS-80-Model-III-Simple-Midi-Out). Its framed MIDI transport is the starting point for a future parallel protocol, not currently compatible with this diagnostic.

## Development roadmap
1. Validate level conversion and hardware BUSY.
2. Implement and test PARTEST and Pico diagnostic firmware.
3. Port framed MIDI OUT and 24 PPQN clock generation.
4. Add isolated MIDI IN, timestamped receive FIFO and input monitoring.
5. Integrate MIDISD and EMTPLAY after hardware tests.
