; Intel syntax
 
locked:                     ; The lock variable. 1 = locked, 0 = unlocked.
     dd      0
 
spin_lock:
    mov     eax, 1          ; Set the EAX register to 1.
    xchg    eax, [locked]   ; Swap the EAX register with the lock variable.
                            ; This will always store 1 in the lock, leaving
                            ; previous value in the EAX register.

    test    eax, eax        ; Test EAX against itself. Among other things, this will
                            ; set the processor's Zero Flag if EAX is 0.
                            ; If EAX == 0, then the lock was unlocked and we just locked it.
                            ; Else: EAX is 1 and we didn't acquire the lock.

    jnz     spin_lock       ; If the Zero Flag is not set, the lock was previously locked,
                            ; so we need to "spin" back up top until it becomes unlocked.

    ret                     ; If we're here, the lock has been acquired, so 
                            ; return to the calling function.

spin_unlock:
    mov     eax, 0          ; Set the EAX register to 0.
    xchg    eax, [locked]   ; Swap the EAX register and the lock variable.
    ret                     ; The lock has been released.
