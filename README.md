# TRS-80 Model III Pico MIDI

Experimental external MIDI interface for the TRS-80 Model III parallel printer port and Raspberry Pi Pico 2 (RP2350). Target: 48 KB Model III, LDOS 5.3.1, FreHD. No internal computer modification. MIT licence.

## Revision 0.1 — experimental prototype

- [Bill of materials](hardware/BOM.md) · [CSV](hardware/BOM.csv)
- [Hardware interface and bring-up](hardware/INTERFACE.md)
- [Printer connector contact diagram](hardware/PRINTER-CONNECTOR.svg)
- [Breadboard data](hardware/BREADBOARD-DATA.svg) · [handshake](hardware/BREADBOARD-HANDSHAKE.svg) · [MIDI](hardware/BREADBOARD-MIDI.svg) · [power](hardware/BREADBOARD-POWER.svg)
- [Placement](hardware/PLACEMENT.csv) · [Wiring](hardware/WIRING.csv)
- [Pico 2 firmware](firmware/README.md) · [Protocol](docs/PROTOCOL.md)
- [EMTPICO coding demo](examples/emtplay/README.md) · [Executable](examples/emtplay/EMTPICO.CMD) · [Z80 source](examples/emtplay/PARPORT.ASM)

![Model III printer connector](hardware/PRINTER-CONNECTOR.svg)

The interface captures one byte per printer strobe in hardware, asserts BUSY until the Pico accepts it, and returns two data bits plus a valid flag on the printer status inputs. The firmware has an 8 KiB playback FIFO, 4 KiB MIDI input FIFO, tempo-aware MIDI Clock and DIN MIDI output. Input bytes can be retrieved by an idle host; timestamps, concurrent host readback during playback and external clock following are future work.

EMTPICO is a native Z80 example with FreHD file browser, EMT-10 native/GM/Piano modes, note display, and framed timing. The repository bundles its internal parser build seed; it does not depend on another repository.

## Validation and bring-up

Host-side Z80 and playback engine simulations passed. Pico SDK compilation, actual electrical validation, real-world transfer rates, MIDI playback and input readback remain unverified. Do not connect the computer until pin orientation, ground continuity, voltage levels, strobe capture and BUSY timing are verified. A separate interactive diagnostic application is not yet supplied.

Credits: Roy Antaw; George Phillips (TRSvid, trs80gp); Frédéric Vecoven (FreHD); Radio Shack Model III Technical Reference Manual (1981); Yamaha EMT-10 documentation.
