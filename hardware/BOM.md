# Bill of materials — rev 0.1

One prototype, MIDI IN and OUT. Verify connector and adapter dimensions. No prices or physical tests yet.

| Reference | Qty | Component | Notes |
|---|---:|---|---|
| U1 | 1 | Raspberry Pi Pico 2 | RP2350, 3.3 V GPIO |
| U2 | 1 | SN74LVC574A | Octal latch, 3.3 V; adapter |
| U3 | 1 | SN74LVC74A | Dual D flip-flop, 3.3 V; adapter |
| U4/U7 | 2 | 74LVC1G17 | Schmitt buffer, 3.3 V, 5 V tolerant input; adapter |
| U5/U6 | 2 | SN74AHCT125 | Quad 5 V buffer; DIP or adapter |
| U8 | 1 | 6N137 | DIP-8; verify input current rating |
| D1 | 1 | 1N4148 | Reverse protection |
| R1-R3 | 3 | 220 ohm 1/4 W | MIDI |
| R4 | 1 | 330 ohm 1/4 W | LED; 150–220 ohm optional |
| R5 | 1 | 1 kohm | 6N137 pull-up |
| R6-R12 | 7 | 10 kohm | Logic startup and strobe bias |
| C1-C10 | 10 | 100 nF ceramic | 7 local bypass plus spares |
| C11-C12 | 2 | 10 uF >=10 V | Rail filtering |
| C13 | 1 | 47 uF >=10 V | Optional bulk; consider USB inrush |
| LED1 | 1 | 3 mm blue LED | High brightness |
| J1 | 1 | 34-contact female card-edge connector | Verify pitch and key against Model III |
| W1 | 1 | 34-way ribbon cable | 30–50 cm prototype |
| J2 | 1 | Matching breakout/IDC | Verify numbering |
| J3/J4 | 2 | 5-pin DIN female 180 degree | MIDI IN/OUT |
| H1/H2 | 2 | 20-way female header | Pico socket |
| H3/H4 | 2 | 20-way male header | If not already fitted |
| S1 | 1 | DIP-8 socket | Optional |
| BB1/BB2 | 2 | 830-point solderless breadboard | Full-size 63 row |
| PS1 | 1 | 5 V USB supply 1 A | Single source |
| W2 | 1 | Micro-USB data cable | Programming/power |
| CASE1 | 1 | ABS enclosure | Optional |
| MISC | 1 | Jumper wires, SMD adapters, hardware | As required |

Use AHCT rather than HC for 5 V outputs driven by 3.3 V logic. See [interface](INTERFACE.md).
