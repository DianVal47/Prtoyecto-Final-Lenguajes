; Código TAC Generado
; fuente: 03_while_anidado.fi
; fecha: 2026-12-02 06:04:41
    i = 1
L0:
    t0 = i <= 3
    ifFalse t0 goto L1
    j = 1
L2:
    t1 = j <= 10
    ifFalse t1 goto L3
    t2 = i * j
    t3 = t2 % 2
    t4 = t3 == 0
    ifFalse t4 goto L4
    t5 = i * j
    print t5
    goto L5
L4:
    t6 = j == 10
    ifFalse t6 goto L6
    t7 = -1
    print t7
L6:
L5:
    t8 = j + 1
    j = t8
    goto L2
L3:
    t9 = i + 1
    i = t9
    goto L0
L1:
