# TRS-80 Model III Pico MIDI

Experimental external MIDI interface for the TRS-80 Model III parallel printer port and Raspberry Pi Pico 2 (RP2350). Target: 48 KB Model III, LDOS 5.3.1, FreHD. No internal computer modification. MIT licence.

## Interface overview

![TRS-80 Model III Pico 2 parallel MIDI interface overview](hardware/INTERFACE-OVERVIEW.svg)

The diagram shows the 8-bit printer data path, hardware BUSY handshake, status-line return path, Pico 2 playback and input buffers, isolated MIDI IN and buffered MIDI OUT with MIDI Clock. It is a functional overview; use the detailed wiring diagrams for assembly.

## Revision 0.1 — experimental prototype

- [Bill of materials](hardware/BOM.md) · [CSV](hardware/BOM.csv)
- [Hardware interface and bring-up](hardware/INTERFACE.md)
- [Printer connector contact diagram](hardware/PRINTER-CONNECTOR.svg)
- [Breadboard data](hardware/BREADBOARD-DATA.svg) · [handshake](hardware/BREADBOARD-HANDSHAKE.svg) · [MIDI](hardware/BREADBOARD-MIDI.svg) · [power](hardware/BREADBOARD-POWER.svg)
- [Placement](hardware/PLACEMENT.csv) · [Wiring](hardware/WIRING.csv)
- [Pico 2 firmware](firmware/README.md) · [Protocol](docs/PROTOCOL.md)
- [EMTPICO coding demo](examples/emtplay/README.md) · [Executable](examples/emtplay/EMTPICO.CMD) · [Z80 source](examples/emtplay/PARPORT.ASM)

The interface captures one byte per printer strobe in hardware, asserts BUSY until the Pico accepts it, and returns two data bits plus a valid flag on the printer status inputs. The firmware has an 8 KiB playback FIFO, 4 KiB MIDI input FIFO, tempo-aware MIDI Clock and DIN MIDI output. Input bytes can be retrieved by an idle host; timestamps, concurrent host readback during playback and external clock following are future work.

EMTPICO is a native Z80 example with FreHD file browser, EMT-10 native/GM/Piano modes, note display, and framed timing. The repository bundles its internal parser build seed; it does not depend on another repository.

## Prototype breadboard layout

The two full-size breadboards form a single prototype. Each drawing is a separate wiring layer of the same assembly; they are not alternative circuits. Use the [placement table](hardware/PLACEMENT.csv) and [pin-by-pin wiring table](hardware/WIRING.csv) alongside these diagrams.

### 1. Parallel data bus

![Breadboard layout — eight-bit data capture and Pico 2 connections](hardware/BREADBOARD-DATA.svg)

### 2. STROBE, BUSY and status return

![Breadboard layout — hardware handshaking and status return wiring](hardware/BREADBOARD-HANDSHAKE.svg)

### 3. MIDI IN and MIDI OUT

![Breadboard layout — isolated MIDI input and buffered MIDI output](hardware/BREADBOARD-MIDI.svg)

### 4. Power and ground

![Breadboard layout — 3.3 V and 5 V power distribution](hardware/BREADBOARD-POWER.svg)

Use separate 3.3 V and 5 V supply rails with common logic ground. The MIDI IN cable side remains isolated. The printer port supplies no power.

## Model III printer edge connector

![Model III printer connector contact map](hardware/PRINTER-CONNECTOR.svg)

Logical contact map only: verify actual mating orientation and continuity on the computer before connecting the interface.

## Validation and bring-up

Host-side Z80 and playback engine simulations passed. Pico SDK compilation, actual electrical validation, real-world transfer rates, MIDI playback and input readback remain unverified. Do not connect the computer until pin orientation, ground continuity, voltage levels, strobe capture and BUSY timing are verified. A separate interactive diagnostic application is not yet supplied.

Credits: Roy Antaw; George Phillips (TRSvid, trs80gp); Frédéric Vecoven (FreHD); Radio Shack Model III Technical Reference Manual (1981); Yamaha EMT-10 documentation.
