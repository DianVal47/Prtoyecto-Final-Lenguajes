# parser.py
# Gramatica de FI-Lang con ply.yacc (LALR(1)) que construye el AST (Pareja 1).
import os
import ply.yacc as yacc

from lexer import tokens, crear_lexer, find_column  # noqa: F401 (yacc necesita tokens)
from ast_nodes import (
    ProgramNode, DeclNode, AssignNode, BinOpNode, UnaryOpNode, LiteralNode,
    VarNode, IfNode, WhileNode, ReadNode, PrintNode, ErrorNode,
)

# de menor a mayor precedencia
precedence = (
    ("nonassoc", "IFX"),    # precedencia ficticia para if sin else
    ("nonassoc", "ELSE"),
    ("left", "OR"),
    ("left", "AND"),
    ("nonassoc", "EQ", "NEQ", "LT", "LE", "GT", "GE"),
    ("left", "PLUS", "MINUS"),
    ("left", "TIMES", "DIVIDE", "MOD"),
    ("right", "UMINUS", "NOT"),
)

# aqui se juntan los errores de sintaxis de la compilacion actual
errores_sintacticos = []


# ---------- programa y listas de sentencias ----------

def p_program(p):
    "program : stmt_list"
    p[0] = ProgramNode(p[1])


def p_stmt_list(p):
    "stmt_list : stmt_list stmt"
    p[0] = p[1] + [p[2]]


def p_stmt_list_empty(p):
    "stmt_list : "
    p[0] = []


def p_block(p):
    "block : LBRACE stmt_list RBRACE"
    p[0] = p[2]


# ---------- sentencias ----------

def p_stmt_decl(p):
    "stmt : type ID SEMI"
    p[0] = DeclNode(p[1], p[2], None, p.lineno(2))


def p_stmt_decl_init(p):
    "stmt : type ID ASSIGN expr SEMI"
    p[0] = DeclNode(p[1], p[2], p[4], p.lineno(2))


def p_type(p):
    """type : INT
            | FLOAT
            | BOOL"""
    p[0] = p[1]


def p_stmt_assign(p):
    "stmt : ID ASSIGN expr SEMI"
    p[0] = AssignNode(p[1], p[3], p.lineno(1))


def p_stmt_if(p):
    "stmt : IF LPAREN expr RPAREN block %prec IFX"
    p[0] = IfNode(p[3], p[5], None, p.lineno(1))


def p_stmt_if_else(p):
    "stmt : IF LPAREN expr RPAREN block ELSE block"
    p[0] = IfNode(p[3], p[5], p[7], p.lineno(1))


def p_stmt_while(p):
    "stmt : WHILE LPAREN expr RPAREN block"
    p[0] = WhileNode(p[3], p[5], p.lineno(1))


def p_stmt_read(p):
    "stmt : READ LPAREN ID RPAREN SEMI"
    p[0] = ReadNode(p[3], p.lineno(1))


def p_stmt_print(p):
    "stmt : PRINT LPAREN expr RPAREN SEMI"
    p[0] = PrintNode(p[3], p.lineno(1))


def p_stmt_error(p):
    """stmt : error SEMI
            | error RBRACE"""
    # recuperacion: se brinca hasta el siguiente ; o } y se deja un ErrorNode
    # para que el arbol quede parcial en lugar de perderse todo
    p[0] = ErrorNode(p.lineno(1))


# ---------- expresiones ----------

def p_expr_binop(p):
    """expr : expr OR expr
            | expr AND expr
            | expr EQ expr
            | expr NEQ expr
            | expr LT expr
            | expr LE expr
            | expr GT expr
            | expr GE expr
            | expr PLUS expr
            | expr MINUS expr
            | expr TIMES expr
            | expr DIVIDE expr
            | expr MOD expr"""
    p[0] = BinOpNode(p[2], p[1], p[3], p.lineno(2))


def p_expr_uminus(p):
    "expr : MINUS expr %prec UMINUS"
    p[0] = UnaryOpNode("-", p[2], p.lineno(1))


def p_expr_not(p):
    "expr : NOT expr"
    p[0] = UnaryOpNode("!", p[2], p.lineno(1))


def p_expr_group(p):
    "expr : LPAREN expr RPAREN"
    p[0] = p[2]


def p_expr_id(p):
    "expr : ID"
    p[0] = VarNode(p[1], p.lineno(1))


def p_expr_int(p):
    "expr : INTNUM"
    p[0] = LiteralNode(p[1], "int", p.lineno(1))


def p_expr_float(p):
    "expr : FLOATNUM"
    p[0] = LiteralNode(p[1], "float", p.lineno(1))


def p_expr_bool(p):
    """expr : TRUE
            | FALSE"""
    p[0] = LiteralNode(p[1], "bool", p.lineno(1))


def p_error(p):
    if p is None:
        errores_sintacticos.append({
            "tipo": "Sintáctico",
            "mensaje": "fin de archivo inesperado (falta '}' o ';'?)",
            "linea": "EOF",
            "columna": "-",
        })
        return
    col = find_column(p.lexer.lexdata, p)
    errores_sintacticos.append({
        "tipo": "Sintáctico",
        "mensaje": f"token inesperado '{p.value}' ({p.type})",
        "linea": p.lineno,
        "columna": col,
    })


# parser.out se genera en la carpeta del proyecto para revisar conflictos
_carpeta = os.path.dirname(os.path.abspath(__file__))
_parser = yacc.yacc(debug=True, debugfile="parser.out", outputdir=_carpeta, write_tables=False)


def analizar(codigo):
    """Regresa (ast, errores). errores trae los lexicos y los sintacticos juntos."""
    errores_sintacticos.clear()
    lx = crear_lexer()
    ast = _parser.parse(codigo, lexer=lx, tracking=True)
    errores = lx.errores + list(errores_sintacticos)
    return ast, errores


if __name__ == "__main__":
    import sys
    src = open(sys.argv[1], encoding="utf-8").read()
    arbol, errs = analizar(src)
    print(arbol)
    for e in errs:
        print(e)
