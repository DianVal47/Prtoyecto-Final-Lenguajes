# ast_nodes.py
# Contrato de clases del AST para FI-Lang (Pareja 1).
# Todas las clases heredan de ASTNode y tienen children() para que
# el visualizador (Pareja 3) pueda recorrer cualquier nodo igual.


class ASTNode:
    def __init__(self, lineno=0):
        self.lineno = lineno

    def children(self):
        # regresa lista de (nombre_del_atributo, nodo_hijo)
        return []

    def etiqueta(self):
        # texto que se muestra en la imagen del arbol
        return type(self).__name__


class ProgramNode(ASTNode):
    def __init__(self, statements):
        super().__init__(1)
        self.statements = statements

    def children(self):
        return [("stmt", s) for s in self.statements if s is not None]


class DeclNode(ASTNode):
    # int x = 10;   float y;
    def __init__(self, var_type, var_name, expr=None, lineno=0):
        super().__init__(lineno)
        self.var_type = var_type
        self.var_name = var_name
        self.expr = expr

    def children(self):
        return [("expr", self.expr)] if self.expr is not None else []

    def etiqueta(self):
        return f"DeclNode\n({self.var_type} {self.var_name})"


class AssignNode(ASTNode):
    def __init__(self, var_name, expr, lineno=0):
        super().__init__(lineno)
        self.var_name = var_name
        self.expr = expr

    def children(self):
        return [("expr", self.expr)] if self.expr is not None else []

    def etiqueta(self):
        return f"AssignNode\n({self.var_name})"


class BinOpNode(ASTNode):
    def __init__(self, op, left, right, lineno=0):
        super().__init__(lineno)
        self.op = op
        self.left = left
        self.right = right

    def children(self):
        return [("left", self.left), ("right", self.right)]

    def etiqueta(self):
        return f"BinOpNode\n({self.op})"


class UnaryOpNode(ASTNode):
    # -x   !x
    def __init__(self, op, expr, lineno=0):
        super().__init__(lineno)
        self.op = op
        self.expr = expr

    def children(self):
        return [("expr", self.expr)]

    def etiqueta(self):
        return f"UnaryOpNode\n({self.op})"


class LiteralNode(ASTNode):
    # value se guarda como texto tal cual viene del codigo (10, 3.5, true)
    def __init__(self, value, lit_type, lineno=0):
        super().__init__(lineno)
        self.value = value
        self.lit_type = lit_type

    def etiqueta(self):
        return f"LiteralNode\n({self.value})"


class VarNode(ASTNode):
    def __init__(self, var_name, lineno=0):
        super().__init__(lineno)
        self.var_name = var_name

    def etiqueta(self):
        return f"VarNode\n({self.var_name})"


class IfNode(ASTNode):
    def __init__(self, cond, then_body, else_body=None, lineno=0):
        super().__init__(lineno)
        self.cond = cond
        self.then_body = then_body
        self.else_body = else_body

    def children(self):
        hijos = [("cond", self.cond)]
        hijos += [("then", s) for s in self.then_body if s is not None]
        if self.else_body:
            hijos += [("else", s) for s in self.else_body if s is not None]
        return hijos


class WhileNode(ASTNode):
    def __init__(self, cond, body, lineno=0):
        super().__init__(lineno)
        self.cond = cond
        self.body = body

    def children(self):
        return [("cond", self.cond)] + [("body", s) for s in self.body if s is not None]


class ReadNode(ASTNode):
    def __init__(self, var_name, lineno=0):
        super().__init__(lineno)
        self.var_name = var_name

    def etiqueta(self):
        return f"ReadNode\n({self.var_name})"


class PrintNode(ASTNode):
    def __init__(self, expr, lineno=0):
        super().__init__(lineno)
        self.expr = expr

    def children(self):
        return [("expr", self.expr)]


class ErrorNode(ASTNode):
    # se pone en lugar de una sentencia que tuvo error de sintaxis,
    # asi el arbol queda "parcial" pero no se rompe todo
    def __init__(self, lineno=0):
        super().__init__(lineno)

    def etiqueta(self):
        return f"ErrorNode\n(linea {self.lineno})"
