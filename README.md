# Compilador FI-Lang (PLY + TAC + Graphviz + Flet)

Proyecto final de Lenguajes. Compilador front-end para el lenguaje FI-Lang:
análisis léxico y sintáctico con PLY, construcción del AST, generación de
Código de Tres Direcciones (TAC), imagen del AST con Graphviz e interfaz en Flet.

## Requisitos

- Python 3.10 o más nuevo
- Graphviz instalado en el sistema y agregado al PATH (https://graphviz.org/download/)
- Librerías de Python:

```
pip install -r requirements.txt
```

## Cómo se usa

Interfaz gráfica:

```
python app_flet.py
python app_flet.py pruebas/01_factorial.fi   (abre con ese archivo cargado)
```

Desde consola (genera el .tac en salidas/):

```
python tac_exporter.py pruebas/01_factorial.fi
```

Batería de pruebas (compila todo lo de pruebas/ y pruebas/errores/):

```
python pruebas/correr_pruebas.py
```

## Estructura

| Archivo | Responsable | Qué hace |
|---|---|---|
| ast_nodes.py | Pareja 1 | Clases de los nodos del AST |
| lexer.py | Pareja 1 | Tokens con línea y columna (ply.lex) |
| parser.py | Pareja 1 | Gramática LALR(1) y AST (ply.yacc) |
| parser.out | Pareja 1 | Reporte de PLY, sin conflictos |
| tac_generator.py | Pareja 2 | Visitor que genera el TAC |
| tac_exporter.py | Pareja 2 | Guarda el TAC en .tac |
| compilador.py | Pareja 2 | Une lexer, parser y TAC |
| pruebas/ | Pareja 1 y 2 | Programas .fi y script de pruebas |
| ast_visualizer.py | Integrante 5 | AST a PNG con Graphviz |
| app_flet.py | Integrante 5 | Interfaz gráfica |
| BITACORA_EQUIPO.md | Todos | Bitácora de hitos |
