# app_flet.py
# Interfaz grafica del compilador FI-Lang en Flet (Pareja 3 / Integrante 5).
# Panel izquierdo: editor + botones. Panel derecho: 3 pestañas.
# Correr:  python app_flet.py            (ventana de escritorio)
#          python app_flet.py archivo.fi (abre con ese archivo cargado)
import base64
import os
import sys
import time

import flet as ft

from compilador import compilar
from ast_visualizer import ASTVisualizer
from tac_exporter import exportar_tac

CARPETA = os.path.dirname(os.path.abspath(__file__))
CARPETA_IMG = os.path.join(CARPETA, "ast_imagenes")
CARPETA_SALIDAS = os.path.join(CARPETA, "salidas")

EJEMPLO = """// Código Fuente en FI-Lang
int n = 4;
int fact = 1;
while (n > 1) {
    fact = fact * n;
    n = n - 1;
}
print(fact);
"""


def main(page: ft.Page):
    page.title = "Compilador FI-Lang (Sprint 6h) | UNAM"
    page.window.width = 1300
    page.window.height = 800
    page.padding = 12

    estado = {"archivo": None, "tac": ""}

    # ---------------- panel izquierdo ----------------
    texto_inicial = EJEMPLO
    if len(sys.argv) > 1 and sys.argv[1].endswith(".fi") and os.path.exists(sys.argv[1]):
        with open(sys.argv[1], encoding="utf-8") as f:
            texto_inicial = f.read()
        estado["archivo"] = sys.argv[1]

    editor = ft.TextField(
        value=texto_inicial,
        multiline=True,
        min_lines=30,
        expand=True,
        text_style=ft.TextStyle(font_family="monospace", size=14),
        label="Código fuente (.fi)",
    )
    lbl_archivo = ft.Text(os.path.basename(estado["archivo"]) if estado["archivo"] else "sin archivo", size=12, italic=True)
    lbl_estado = ft.Text("Listo", size=12)

    # ---------------- pestaña 1: tokens ----------------
    tabla_tokens = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Tipo de Token")),
            ft.DataColumn(ft.Text("Lexema")),
            ft.DataColumn(ft.Text("Línea"), numeric=True),
            ft.DataColumn(ft.Text("Columna"), numeric=True),
        ],
        rows=[],
    )
    tab_tokens = ft.Column([tabla_tokens], scroll=ft.ScrollMode.ALWAYS, expand=True)

    # ---------------- pestaña 2: imagen del AST ----------------
    ast_image = ft.Image(src="", visible=False, fit=ft.ImageFit.CONTAIN)
    aviso_ast = ft.Text("Presiona Compilar para ver el árbol", italic=True)
    tab_ast = ft.Column(
        [aviso_ast, ft.Row([ast_image], scroll=ft.ScrollMode.ALWAYS)],
        scroll=ft.ScrollMode.ALWAYS,
        expand=True,
    )

    # ---------------- pestaña 3: TAC / errores ----------------
    salida = ft.TextField(
        multiline=True,
        read_only=True,
        expand=True,
        min_lines=30,
        text_style=ft.TextStyle(font_family="monospace", size=14),
    )

    tabs = ft.Tabs(
        expand=True,
        selected_index=0,
        tabs=[
            ft.Tab(text="1. Tokens", content=tab_tokens),
            ft.Tab(text="2. AST Gráfico (PNG)", content=tab_ast),
            ft.Tab(text="3. Código TAC / Errores", content=salida),
        ],
    )

    # ---------------- acciones ----------------
    def on_compile(e):
        res = compilar(editor.value or "")

        # tabla de tokens
        tabla_tokens.rows = [
            ft.DataRow(cells=[
                ft.DataCell(ft.Text(tipo)),
                ft.DataCell(ft.Text(str(lexema))),
                ft.DataCell(ft.Text(str(linea))),
                ft.DataCell(ft.Text(str(col))),
            ])
            for (tipo, lexema, linea, col) in res["tokens"]
        ]

        # imagen del AST (aunque haya errores se dibuja el arbol parcial)
        if res["ast"] is not None:
            viz = ASTVisualizer()
            img_path = viz.render(res["ast"], filename=f"ast_{int(time.time())}", carpeta=CARPETA_IMG)
            with open(img_path, "rb") as f:
                ast_image.src_base64 = base64.b64encode(f.read()).decode()
            ast_image.visible = True
            aviso_ast.value = os.path.basename(img_path)
        else:
            ast_image.visible = False
            aviso_ast.value = "No se pudo construir el árbol"

        # TAC o lista de errores
        if res["errores"]:
            lineas = [f"Se encontraron {len(res['errores'])} error(es):", ""]
            for err in res["errores"]:
                lineas.append(f"[{err['tipo']}] línea {err['linea']}, columna {err['columna']}: {err['mensaje']}")
            salida.value = "\n".join(lineas)
            salida.color = ft.Colors.RED_700
            estado["tac"] = ""
            lbl_estado.value = "Compilación con errores"
            tabs.selected_index = 2
        else:
            salida.value = res["tac"]
            salida.color = None
            estado["tac"] = res["tac"]
            lbl_estado.value = f"Compilación exitosa: {len(res['tokens'])} tokens, {len(res['tac'].splitlines())} líneas TAC"
        page.update()

    def archivo_elegido(e: ft.FilePickerResultEvent):
        if e.files and e.files[0].path:
            ruta = e.files[0].path
            with open(ruta, encoding="utf-8") as f:
                editor.value = f.read()
            estado["archivo"] = ruta
            lbl_archivo.value = os.path.basename(ruta)
            lbl_estado.value = "Archivo cargado"
            page.update()

    def guardar_elegido(e: ft.FilePickerResultEvent):
        if e.path:
            ruta = e.path if e.path.endswith(".tac") else e.path + ".tac"
            exportar_tac(estado["tac"], ruta, lbl_archivo.value)
            lbl_estado.value = f"TAC exportado a {ruta}"
            page.update()

    picker_abrir = ft.FilePicker(on_result=archivo_elegido)
    picker_guardar = ft.FilePicker(on_result=guardar_elegido)
    page.overlay.extend([picker_abrir, picker_guardar])

    def on_cargar(e):
        picker_abrir.pick_files(dialog_title="Cargar programa", allowed_extensions=["fi"])

    def on_exportar(e):
        if not estado["tac"]:
            lbl_estado.value = "Primero compila sin errores"
            page.update()
            return
        nombre = os.path.splitext(lbl_archivo.value)[0] if estado["archivo"] else "programa"
        if page.web:
            # en navegador no hay dialogo de guardar, se guarda directo en salidas/
            ruta = exportar_tac(estado["tac"], os.path.join(CARPETA_SALIDAS, nombre + ".tac"), lbl_archivo.value)
            lbl_estado.value = f"TAC exportado a {ruta}"
            page.update()
        else:
            picker_guardar.save_file(dialog_title="Exportar TAC", file_name=nombre + ".tac", allowed_extensions=["tac"])

    botones = ft.Row([
        ft.ElevatedButton("Cargar .fi", icon=ft.Icons.FOLDER_OPEN, on_click=on_cargar),
        ft.ElevatedButton("Compilar", icon=ft.Icons.PLAY_ARROW, on_click=on_compile),
        ft.ElevatedButton("Exportar .tac", icon=ft.Icons.SAVE, on_click=on_exportar),
    ])

    panel_izq = ft.Container(
        ft.Column([botones, lbl_archivo, editor, lbl_estado], expand=True),
        width=480,
    )
    panel_der = ft.Container(tabs, expand=True)

    page.add(ft.Row([panel_izq, ft.VerticalDivider(width=1), panel_der], expand=True))


if __name__ == "__main__":
    if "--web" in sys.argv:
        ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=8550)
    else:
        ft.app(target=main)
