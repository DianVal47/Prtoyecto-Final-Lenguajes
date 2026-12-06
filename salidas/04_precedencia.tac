; Código TAC Generado
; fuente: 04_precedencia.fi
; fecha: 2026-12-02 06:04:41
    t0 = 3 * 4
    t1 = 2 + t0
    x = t1
    t2 = 2 + 3
    t3 = t2 * 4
    y = t3
    t4 = 10 - 4
    t5 = t4 - 3
    z = t5
    t6 = -x
    t7 = y % 3
    t8 = t6 + t7
    w = t8
    t9 = x < y
    t10 = z == 3
    t11 = !t10
    t12 = t9 && t11
    t13 = t12 || false
    ok = t13
    print x
    print w
    print ok
