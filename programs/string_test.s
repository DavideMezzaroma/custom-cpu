ascii:  "Hello, World!\n"

    movi r5, 15
loop:
    pop r1
    sti r1, 0
    subi r5, 1
    cmpi r5, 0
    movi r2, end
    je r2
    movi r2, loop
    jmp r2
end:
    hlt
