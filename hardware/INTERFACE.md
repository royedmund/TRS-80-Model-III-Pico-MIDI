# Parallel interface — revision 0.1

Prototype, not a production circuit. See the [contact map](PRINTER-CONNECTOR.svg), [BOM](BOM.md), [placement](PLACEMENT.csv) and [wiring](WIRING.csv). The four breadboard views show the same assembly in layers. Use two full-size 830-point boards and suitable pin-numbered adapters. Match net labels and use a free hole in the corresponding five-hole strip; wire crossings are not junctions. Bridge split power rails. Never connect 5 V to Pico 3V3 OUT. Use one USB power source for Pico and external 5 V logic (VBUS); the printer port supplies no power.

## Host printer port

F8h OUT latches D0..D7 and generates active-low STROBE; F8h IN reads status: bit 7 BUSY, bit 6 OUTPAPER, bit 5 UNIT SELECT, bit 4 FAULT. See Radio Shack Model III Technical Reference Manual (1981), I/O port description and figure 12. Verify physical connector numbering and signal polarity against the computer before wiring. The contact diagram is a logical two-face map, not an asserted mating-side orientation.

| Contact | Signal | Interface |
|---:|---|---|
| 1 | STROBE | U4 input, rising edge to U2/U3 |
| 3,5,7,9,11,13,15,17 | D0..D7 | U2 D0..D7 |
| 21 | BUSY | U5 channel 1 from U3 Q |
| 23 | OUTPAPER | U5 channel 2 / return bit 0 |
| 25 | UNIT SELECT | U5 channel 3 / return bit 1 |
| 28 | FAULT | U5 channel 4 / return valid |
| 2,4,6,8,10,12,14,16,18,20,22,24,27,31,33,34 | Ground | Common logic ground (verify continuity) |
| 19,26,29,30,32 | Unused in this project | Leave open |

## Logic and Pico GPIO

U2 LVC574A powered at 3.3 V, /OE low, captures printer data at trailing edge of strobe; U4 LVC1G17 conditions strobe (10k pull-up). U3 LVC74A first flip-flop D high, CLK from U4, Q asserts BUSY. /PRE defaults low (10k to ground), /CLR high (10k to 3.3 V); firmware releases PRE before pulsing CLR. Do not assert both low. Unused logic inputs tied to defined levels. U5 AHCT125 powered at 5 V buffers all four status signals; /OE low. GP13..15 have 10k pull-downs. This is a custom interface, not a printer. Never issue OUT when BUSY high. A host ignoring BUSY can overwrite the latch. Verify data setup/hold and pulse timing with an oscilloscope before attaching the computer.

| GPIO | Pico physical pin | Function |
|---|---:|---|
| GP0 | 1 | MIDI TX |
| GP1 | 2 | MIDI RX |
| GP2..9 | 4,5,6,7,9,10,11,12 | Q0..Q7 |
| GP10 | 14 | BUSY Q feedback |
| GP11 | 15 | /CLR |
| GP12 | 16 | /PRE |
| GP13 | 17 | Return bit 0 |
| GP14 | 19 | Return bit 1 |
| GP15 | 20 | Return valid |
| GP16 | 21 | Blue LED through 330 ohm |
| 3V3 OUT | 36 | 3.3 V logic |
| VBUS | 40 | USB 5 V logic |

## MIDI

U6 AHCT125 at 5 V buffers GP0, 10k pull-up to 3.3 V. DIN OUT pin 4 to 5 V through 220 ohm, pin 5 to buffer output through 220 ohm, pin 2 to ground. UART0 31250 8N1. Disable unused channels and tie inputs to defined levels.

DIN IN pin 4 through 220 ohm to U8 6N137 pin 2, DIN IN pin 5 to U8 pin 3; D1 1N4148 antiparallel (cathode at pin 2). Pin 8 +5 V, 7 +5 V (enable), 5 ground, pin 6 open collector with 1k pull-up to +5 V. U7 LVC1G17 at 3.3 V accepts 5 V input and drives GP1. DIN IN pin 2/shell isolated; no connection to logic ground. DIN pin numbers are electrical identifiers, not assumed socket orientation. Select optocoupler with guaranteed operation at the specified MIDI loop current. Fit 100 nF bypass at each IC. Verify supply, logic levels and MIDI current before connection.

## Bring-up sequence

1. Assemble and continuity-check with power off; check no short between 5 V, 3.3 V and ground. Verify adapter pin numbering individually.
2. Power via USB only, without host or MIDI connected; measure rails and verify reset BUSY assertion/release.
3. Use controlled TTL test pulses and data patterns to check latch and BUSY; never apply 5 V directly to Pico GPIO. Verify status outputs and pin polarity.
4. With computer off connect the verified printer cable; power interface before host. Use a small diagnostic or manual test with BUSY polling. Check strobe/data hold and correct echo before sending music.
5. Verify MIDI OUT on a scope or MIDI monitor, then connect sound module. Test CLOCKTST.MID in raw and framed modes. Test isolated MIDI input separately.

No physical verification, compiled firmware or measured performance yet. Layout is an engineering proposal; check each net against the relevant manufacturer's datasheet before assembly.
