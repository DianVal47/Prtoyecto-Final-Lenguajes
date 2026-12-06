; Código TAC Generado
; fuente: 05_entrada_salida.fi
; fecha: 2026-12-02 06:04:41
    suma = 0.0
    k = 0
    read n
L0:
    t0 = k < n
    ifFalse t0 goto L1
    read cal
    t1 = suma + cal
    suma = t1
    t2 = k + 1
    k = t2
    goto L0
L1:
    t3 = suma / n
    prom = t3
    t4 = prom >= 6.0
    aprobado = t4
    print prom
    print aprobado
