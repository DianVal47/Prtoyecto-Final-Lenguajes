# compilador.py
# Une las tres partes: lexer/parser (Pareja 1) -> TAC (Pareja 2).
# La interfaz (app_flet.py) y las pruebas llaman a compilar().
from lexer import tokenizar
from parser import analizar
from tac_generator import TACGenerator


def compilar(codigo):
    tokens, _ = tokenizar(codigo)      # para la tabla de tokens
    ast, errores = analizar(codigo)    # errores lexicos + sintacticos

    tac = ""
    if ast is not None and not errores:
        tac = TACGenerator().generate(ast)

    return {
        "tokens": tokens,
        "ast": ast,
        "errores": errores,
        "tac": tac,
    }
