# Parallel transport v0.1

Every byte: wait for F8h bit 7 low, then OUT (F8h),A. The trailing edge of strobe latches data and asserts BUSY; Pico copies byte then clears BUSY if capacity permits. The host must poll before each byte. No automatic retransmission or checksum. Do not connect unpowered interface. Timeout in example is bounded; physical latency not measured.

## Musical playback

Raw mode accepts supported channel messages and complete Yamaha parameter SysEx. Framed mode: F6 followed by decimal 25 or 30 selects host tick rate; F1 followed by six high-to-low 4-bit nibbles sets microseconds per quarter note. F2 followed by length 0..127 and that many musical bytes advances one tick. F3 length and payload drains final group and ends; FC aborts immediately and requests note/pedal cleanup. F6/FC reserved, not valid payload. Complete frames only become eligible after all bytes arrive. Timing is 25/30 Hz; Pico schedules 24 PPQN clock with tempo changes at playback boundaries. 160 ms initial lead, 2 s watchdog, 8192-byte output FIFO. Standard MIDI FA/F8/FC generated locally. Tempo outside 10–600 BPM disables clock only. No clock in raw mode.

## Idle diagnostic and readback (F4 prefix)

Only issue when raw idle, output queue empty, and cleanup complete. After each command wait BUSY low. Status bit 4 valid; bits 6 and 5 return low two bits in that order (bit 6 is response bit 0). A response byte is presented in four pairs, least significant first. F4 02 advances to the next pair; read status after waiting BUSY low. The fourth pair completes the byte. No valid flag means no response. If lost, restart diagnostic or reset interface. All command writes obey BUSY.

| Command | Response |
|---|---|
| F4 00 value | Echo literal value, all 256 possible |
| F4 01 | Pop one raw MIDI input byte; invalid if empty |
| F4 02 | Next pair of current response |
| F4 03 | Flags byte: bit 0 input available, bit 1 input loss |
| F4 04 | Clear MIDI input queue and loss flag; return zero |

Input FIFO 4096 bytes, raw UART data; overflow flagged. No timestamps, external clock following or host input readback while streaming yet. Input capture continues while playing. Hardware status polarity must be verified before relying on readback. No interactive host diagnostic executable yet.
