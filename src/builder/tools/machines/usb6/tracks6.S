| Unrolled copy of the six tracks into the USB ring (notes/35), replacing the ms-multi-output tracks6 stub.
| Keeps the same contract, bytes written, registers, and condition codes: d0 = longwords (frames x 2, the OS stereo
| scale), d1 = ring slot, d3 = starting frame in the block (modulo 32). Each frame contains all six tracks at
| 0x80001858, 128 bytes apart, with byte order reversed for USB. Returns to 0x40002a26.
| The original stub loops over six tracks per frame (43 instructions); this version uses 23 instructions.
        .equ    TRACK_BASE, 0x80001858
        .equ    REJOIN, 0x40002a26
        .text
        .globl  tracks6
tracks6:
        lea     %sp@(-28),%sp
        moveml  %d0/%d2/%d4/%d6/%a0-%a2,%sp@
        movea.l %d1,%a1
        lsrl    #1,%d0
        bles    9f
        moveq   #31,%d4
        movel   %d3,%d6
        lea     TRACK_BASE,%a0
1:      andl    %d4,%d6
        lea     %a0@(0,%d6:l:4),%a2
        movel   %a2@,%d2
        byterev %d2
        movel   %d2,%a1@+
        movel   %a2@(128),%d2
        byterev %d2
        movel   %d2,%a1@+
        movel   %a2@(256),%d2
        byterev %d2
        movel   %d2,%a1@+
        movel   %a2@(384),%d2
        byterev %d2
        movel   %d2,%a1@+
        movel   %a2@(512),%d2
        byterev %d2
        movel   %d2,%a1@+
        movel   %a2@(640),%d2
        byterev %d2
        movel   %d2,%a1@+
        addql   #1,%d6
        subql   #1,%d0
        bgts    1b
9:      moveml  %sp@,%d0/%d2/%d4/%d6/%a0-%a2
        lea     %sp@(28),%sp
        jmp     REJOIN
