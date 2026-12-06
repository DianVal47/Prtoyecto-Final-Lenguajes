; Código TAC Generado
; fuente: 02_if_else.fi
; fecha: 2026-12-02 06:05:34
    read a
    read b
    t0 = a > b
    ifFalse t0 goto L0
    print a
    goto L1
L0:
    print b
L1:
    t1 = a == b
    ifFalse t1 goto L2
    print 0
L2:
