; EMTPLAY Pico 2 parallel transport, Model III only.
; F8h write = printer data/strobe; F8h read bit 7 = BUSY (1 busy).
; The external hardware latch asserts BUSY at the end of STROBE.
; Entry A=byte, preserve AF/BC/DE/HL on success; bounded timeout.
; Only printer-port I/O is used.
ORG 65FBH
PAR_SEND:
    PUSH AF
    IN A,(0F8H)
    AND 80H
    JP NZ,6CA3H ; slow path, AF already saved
    POP AF
    OUT (0F8H),A
    RET
