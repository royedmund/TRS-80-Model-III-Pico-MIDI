# Pico 2 firmware

C++17, Pico SDK 2.x with pico2 support and ARM cross compiler. Build from this directory:

```sh
export PICO_SDK_PATH=/path/to/pico-sdk
cmake -S . -B build -DPICO_BOARD=pico2
cmake --build build
```

Hold BOOTSEL while connecting USB; copy the resulting `parmidi.uf2` to the boot drive. No UF2 included: SDK/compiler are unavailable in the development environment. `main.cpp` implements hardware latch polling, BUSY, status return and UART0 MIDI IN/OUT. `midi_engine.h` implements timed playback and clock. Single-core polling suffices for initial latch-based design; PIO and multicore are not yet implemented. See protocol and hardware docs. MIDI input can be queried when idle only, without timestamps. Blue LED GP16 flashes during buffered playback, steady for faults. Firmware board-level behavior unverified.
