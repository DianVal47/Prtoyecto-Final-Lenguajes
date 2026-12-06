; Código TAC Generado
; fuente: 01_factorial.fi
; fecha: 2026-12-02 06:04:41
    n = 4
    fact = 1
L0:
    t0 = n > 1
    ifFalse t0 goto L1
    t1 = fact * n
    fact = t1
    t2 = n - 1
    n = t2
    goto L0
L1:
    print fact
