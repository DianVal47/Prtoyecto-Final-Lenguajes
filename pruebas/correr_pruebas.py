# correr_pruebas.py
# Bateria de pruebas (Pareja 2). Compila todos los .fi de pruebas/ y pruebas/errores/,
# guarda los .tac en salidas/ y las imagenes del AST en ast_imagenes/.
# Se corre desde la carpeta raiz del proyecto:  python pruebas/correr_pruebas.py
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
os.chdir(RAIZ)

from compilador import compilar            # noqa: E402
from tac_generator import TACGenerator     # noqa: E402
from tac_exporter import exportar_tac      # noqa: E402
from ast_visualizer import render_ast_image  # noqa: E402


def revisar_etiquetas(tac):
    # cada etiqueta L se debe definir una sola vez y todo goto debe apuntar a una que exista
    definidas = re.findall(r"^(L\d+):", tac, re.M)
    usadas = re.findall(r"goto (L\d+)", tac)
    assert len(definidas) == len(set(definidas)), "etiqueta repetida"
    for u in usadas:
        assert u in definidas, f"goto a etiqueta que no existe: {u}"


def revisar_temporales(tac):
    # cada temporal se asigna una sola vez (no hay colision de t0, t1...)
    asignados = re.findall(r"^\s+(t\d+) =", tac, re.M)
    assert len(asignados) == len(set(asignados)), "temporal repetido"


def probar_validos():
    print("== Programas validos ==")
    ok = 0
    carpeta = "pruebas"
    archivos = sorted(f for f in os.listdir(carpeta) if f.endswith(".fi"))
    for nombre in archivos:
        with open(os.path.join(carpeta, nombre), encoding="utf-8") as f:
            res = compilar(f.read())
        base = nombre[:-3]
        assert not res["errores"], f"{nombre} no deberia tener errores: {res['errores']}"
        revisar_etiquetas(res["tac"])
        revisar_temporales(res["tac"])
        exportar_tac(res["tac"], os.path.join("salidas", base + ".tac"), nombre)
        render_ast_image(res["ast"], base)
        print(f"  OK  {nombre:24s} tokens={len(res['tokens']):3d}  lineas TAC={len(res['tac'].splitlines())}")
        ok += 1
    return ok, len(archivos)


def probar_errores():
    print("== Programas con errores (pruebas cruzadas) ==")
    ok = 0
    carpeta = os.path.join("pruebas", "errores")
    archivos = sorted(f for f in os.listdir(carpeta) if f.endswith(".fi"))
    for nombre in archivos:
        with open(os.path.join(carpeta, nombre), encoding="utf-8") as f:
            res = compilar(f.read())
        base = nombre[:-3]
        assert res["errores"], f"{nombre} deberia marcar errores"
        print(f"  OK  {nombre} -> {len(res['errores'])} error(es) detectado(s)")
        for e in res["errores"]:
            print(f"        [{e['tipo']}] linea {e['linea']}, col {e['columna']}: {e['mensaje']}")
        # el generador TAC no debe tronar con el AST parcial
        if res["ast"] is not None:
            tac_parcial = TACGenerator().generate(res["ast"])
            exportar_tac(tac_parcial, os.path.join("salidas", base + "_parcial.tac"), nombre)
            render_ast_image(res["ast"], base)
            print(f"        TAC parcial generado sin tronar ({len(tac_parcial.splitlines())} lineas)")
        ok += 1
    return ok, len(archivos)


def probar_factorial_anexo():
    # el TAC del factorial tiene que salir igual al ejemplo del Anexo 1
    esperado = """    n = 4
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
    print fact"""
    with open(os.path.join("pruebas", "01_factorial.fi"), encoding="utf-8") as f:
        res = compilar(f.read())
    assert res["tac"] == esperado, "el factorial no coincide con el anexo"
    print("== Factorial igual al ejemplo del Anexo 1: OK ==")


if __name__ == "__main__":
    v_ok, v_total = probar_validos()
    e_ok, e_total = probar_errores()
    probar_factorial_anexo()
    print(f"\nResultado: {v_ok}/{v_total} validos, {e_ok}/{e_total} con errores, todo bien")
