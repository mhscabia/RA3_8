.data
result_0: .byte 2
M1: .byte 2
result_1: .byte 2
result_2: .byte 2
result_3: .byte 2
result_4: .byte 2
result_5: .byte 2

.text
.global main

main:
    ldi r16, 5
    push r16
    ldi r16, 3
    push r16
    pop r17
    pop r16
    add r16, r17
    push r16
    pop r16
    sts result_0, r16
    ldi r16, 10
    push r16
    pop r16
    sts M1, r16
    lds r16, M1
    push r16
    ldi r16, 2
    push r16
    pop r17
    pop r16
    mul r16, r17
    push r16
    pop r16
    sts result_1, r16
    ldi r16, 8
    push r16
    ldi r16, 2
    push r16
    pop r17
    pop r16
    sdiv r16, r17
    push r16
    ldi r16, 3
    push r16
    pop r17
    pop r16
    add r16, r17
    push r16
    pop r16
    sts result_2, r16
    ldi r16, 15
    push r16
    ldi r16, 5
    push r16
    pop r17
    pop r16
    sdiv r16, r17
    muls r17, r16
    sub r16, r1
    push r16
    pop r16
    sts result_3, r16
    ldi r16, 2
    push r16
    ldi r16, 3
    push r16
    pop r17
    pop r16
    mov r18, r16
    mov r19, r17
    ldi r16, 1
power_loop_0:
    cp r19, r16
    brlt power_end_0
    mul r16, r18
    inc r19
    rjmp power_loop_0
power_end_0:
    push r16
    pop r16
    sts result_4, r16
    ldi r16, 10
    push r16
    ldi r16, 5
    push r16
    pop r17
    pop r16
    cp r16, r17
    ldi r16, 1
    push r16
    pop r16
    sts result_5, r16
    ldi r16, 10
    push r16
    ldi r16, 5
    push r16
    pop r17
    pop r16
    cp r16, r17
    ldi r16, 1
    push r16
    pop r16
    cpi r16, 0
    breq else_1
    ldi r16, 5
    push r16
    ldi r16, 3
    push r16
    pop r17
    pop r16
    add r16, r17
    push r16
    rjmp endif_1
else_1:
    ldi r16, 5
    push r16
    ldi r16, 3
    push r16
    pop r17
    pop r16
    sub r16, r17
    push r16
endif_1:
