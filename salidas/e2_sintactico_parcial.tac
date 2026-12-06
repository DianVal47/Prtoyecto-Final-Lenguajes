; Código TAC Generado
; fuente: e2_sintactico.fi
; fecha: 2026-12-02 06:04:41
    i = 0
L0:
    t0 = i < 5
    ifFalse t0 goto L1
    t1 = i % 2
    t2 = t1 == 0
    ifFalse t2 goto L2
    ; sentencia con error en linea 5 (omitida)
    goto L3
L2:
    ; sentencia con error en linea 8 (omitida)
L3:
    goto L0
L1:
    print i
