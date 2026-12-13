    movi r1, 0
    movi r2, 1
    movi r5, 1
loop:
    add r1, r2
    mov r3, r1
    mov r1, r2
    mov r2, r3
    movi r3, end
    addi r5, 1
    cmpi r5, 13
    je r3
    movi r3, loop
    jmp r3
end:
    hlt
