movi r1, 10
movi r3, 3
add  r1, r3
subi r1, 5
lshi r1, 2
rshi r1, 1
muli r1, 4
div  r1, r3
xor  r1, r3
andi r1, 15
ori  r1, 9
c2   r3, r3
add  r1, r3
sti  r1, 16
movi r4, 17
movi r5, 8
str  r5, r4
addi r4, 1
movi r5, 10
str  r5, r4
movi r0, 55
movi r1, 0
add  r1, r0
movi r4, 16
movi r5, 19
movi r6, 33
movi r7, 27
cmp  r4, r5
je   r6
ldr  r3, r4
add  r1, r3
addi r4, 1
jmp  r7
sti   r1, 19
ldi  r3, 19
push r3
movi r3, 99
movi r7, 41
push r7
movi r6, 44
jmp  r6
pop  r3
add  r1, r3
hlt
add  r1, r1
cmpi r1, 100
movi r6, 49
jlt  r6
movi r1, 0
pop r7
jmp r7
