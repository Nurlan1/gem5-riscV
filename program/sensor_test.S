.section .text
.globl _start

_start:
    li t0, 0x10000000    # sensor base address
loop:
    lw t1, 0(t0)         # read temperature
    addi t1, t1, 1       # simulate computation
    sw t1, 4(t0)         # write back
    j loop               # repeat indefinitely
