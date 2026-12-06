# tac_exporter.py
# Guarda el codigo TAC en un archivo .tac (Pareja 2).
# Tambien se puede usar desde consola:  python tac_exporter.py pruebas/01_factorial.fi
import os
import sys
from datetime import datetime


def exportar_tac(codigo_tac, ruta_salida, nombre_fuente=None):
    carpeta = os.path.dirname(ruta_salida)
    if carpeta:
        os.makedirs(carpeta, exist_ok=True)
    with open(ruta_salida, "w", encoding="utf-8") as f:
        f.write("; Código TAC Generado\n")
        if nombre_fuente:
            f.write(f"; fuente: {nombre_fuente}\n")
        f.write(f"; fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(codigo_tac)
        f.write("\n")
    return ruta_salida


if __name__ == "__main__":
    from compilador import compilar

    if len(sys.argv) < 2:
        print("uso: python tac_exporter.py archivo.fi [salida.tac]")
        sys.exit(1)

    entrada = sys.argv[1]
    base = os.path.splitext(os.path.basename(entrada))[0]
    salida = sys.argv[2] if len(sys.argv) > 2 else os.path.join("salidas", base + ".tac")

    with open(entrada, encoding="utf-8") as f:
        res = compilar(f.read())

    if res["errores"]:
        print("No se exporto, hay errores:")
        for e in res["errores"]:
            print(f"  [{e['tipo']}] linea {e['linea']}, col {e['columna']}: {e['mensaje']}")
        sys.exit(1)

    exportar_tac(res["tac"], salida, os.path.basename(entrada))
    print(res["tac"])
    print(f"\nTAC guardado en {salida}")
