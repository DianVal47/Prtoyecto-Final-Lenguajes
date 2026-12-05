# lexer.py
# Analizador lexico de FI-Lang con ply.lex (Pareja 1).
import ply.lex as lex

reserved = {
    "int": "INT",
    "float": "FLOAT",
    "bool": "BOOL",
    "if": "IF",
    "else": "ELSE",
    "while": "WHILE",
    "read": "READ",
    "print": "PRINT",
    "true": "TRUE",
    "false": "FALSE",
}

tokens = [
    "ID", "INTNUM", "FLOATNUM",
    "PLUS", "MINUS", "TIMES", "DIVIDE", "MOD",
    "EQ", "NEQ", "LE", "GE", "LT", "GT",
    "AND", "OR", "NOT", "ASSIGN",
    "LPAREN", "RPAREN", "LBRACE", "RBRACE", "SEMI",
] + list(reserved.values())

# operadores de dos caracteres primero (ply ordena las cadenas por longitud)
t_EQ = r"=="
t_NEQ = r"!="
t_LE = r"<="
t_GE = r">="
t_AND = r"&&"
t_OR = r"\|\|"
t_LT = r"<"
t_GT = r">"
t_NOT = r"!"
t_ASSIGN = r"="
t_PLUS = r"\+"
t_MINUS = r"-"
t_TIMES = r"\*"
t_DIVIDE = r"/"
t_MOD = r"%"
t_LPAREN = r"\("
t_RPAREN = r"\)"
t_LBRACE = r"\{"
t_RBRACE = r"\}"
t_SEMI = r";"

t_ignore = " \t\r"
t_ignore_COMMENT = r"//.*"


# el flotante va antes que el entero para que 3.5 no se parta en 3 y .5
def t_FLOATNUM(t):
    r"\d+\.\d+"
    return t


def t_INTNUM(t):
    r"\d+"
    return t


def t_ID(t):
    r"[a-zA-Z_][a-zA-Z0-9_]*"
    t.type = reserved.get(t.value, "ID")
    return t


def t_newline(t):
    r"\n+"
    t.lexer.lineno += len(t.value)


def find_column(texto, token):
    # columna = distancia desde el ultimo salto de linea (empieza en 1)
    ultimo_salto = texto.rfind("\n", 0, token.lexpos)
    return token.lexpos - ultimo_salto


def t_error(t):
    col = find_column(t.lexer.lexdata, t)
    t.lexer.errores.append({
        "tipo": "Léxico",
        "mensaje": f"caracter no valido '{t.value[0]}'",
        "linea": t.lexer.lineno,
        "columna": col,
    })
    t.lexer.skip(1)


_lexer_base = lex.lex()


def crear_lexer():
    # copia limpia del lexer para cada compilacion
    lx = _lexer_base.clone()
    lx.lineno = 1
    lx.errores = []
    return lx


def tokenizar(codigo):
    """Regresa (lista_tokens, errores). Cada token es (tipo, lexema, linea, columna)."""
    lx = crear_lexer()
    lx.input(codigo)
    lista = []
    while True:
        tok = lx.token()
        if not tok:
            break
        lista.append((tok.type, tok.value, tok.lineno, find_column(codigo, tok)))
    return lista, lx.errores


if __name__ == "__main__":
    import sys
    src = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else "int x = 10; // hola\nx = x + 2.5;"
    toks, errs = tokenizar(src)
    for t in toks:
        print(t)
    for e in errs:
        print(e)
