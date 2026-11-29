# EMTPICO — EMTPLAY parallel-port coding demo

Native Z80 application for TRS-80 Model III, 48 KB, LDOS 5.3.1, FreHD and Yamaha EMT-10. All host transfers use printer port F8h. Install the matching [Pico 2 firmware](../../firmware/README.md).

Import `EMTPICO.CMD` as EMTPICO/CMD; copy demo MIDI files to the FreHD card. Run EMTPICO. Select a file (1–9; N next, R restart, U parent). G selects automatic GM reduction, P piano reduction plus bass, N native EMT-10. Modes 2/3 are raw 25/30 Hz and 4/5 framed clock 25/30 Hz. Match actual LDOS timer. CLEAR returns to picker; BREAK exits. MIDI format 0, 16-bit track/delta limits, eight-note EMT-10 polyphony, 2+6 in Bass Split, note and voice display, RAM cache where available.

## Source and build

Run `python build.py`. The included internal `parser-base.bin` contains the licensed parser and FreHD routines, with obsolete I/O code blanked. It is not a runnable player. The builder verifies its hash, assembles overlays and writes EMTPICO.CMD and assembly listing.

| Source | Function |
|---|---|
| PARPORT.ASM | F8h ready poll and byte output |
| EMTFAST.ASM | Bounded BUSY retry and cached reader |
| EMTCLOCK.ASM | Framed events and tempo |
| EMTGM.ASM | GM instrument reduction |
| EMTINFO.ASM / EMTSCORE.ASM | Voice and note displays |
| EMTKEYS.ASM | Picker and playback controls |
| EMTWIRE.ASM | Full-status MIDI output |

Run `python test_gm.py`, `python test_fast.py`, `python test_reduction.py`, `python test_clock.py`, then `g++ -std=c++17 -O2 test_transport.cpp -o /tmp/pico-test && /tmp/pico-test *.wire`. Restricted Z80 and host-side engine simulations; not cycle-accurate, not hardware tests. See TESTS.txt. No third-party songs included.

Credits: Roy Antaw (MIT licence); George Phillips (TRSvid, trs80gp); Frédéric Vecoven (FreHD); Yamaha EMT-10 manual.
