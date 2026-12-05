# tac_generator.py
# Generador de Codigo de Tres Direcciones con patron Visitor (Pareja 2).
# Los visit_ de expresiones regresan la "direccion" donde quedo el valor
# (variable, literal o temporal). Los de sentencias solo agregan instrucciones.


class TACGenerator:
    def __init__(self):
        self.instructions = []
        self.temp_count = 0
        self.label_count = 0

    def new_temp(self):
        t = f"t{self.temp_count}"
        self.temp_count += 1
        return t

    def new_label(self):
        lbl = f"L{self.label_count}"
        self.label_count += 1
        return lbl

    def emit(self, instr):
        self.instructions.append(f"    {instr}")

    def emit_label(self, lbl):
        self.instructions.append(f"{lbl}:")

    def generate(self, root_node):
        # se reinicia todo en cada compilacion para que no choquen t0, L0...
        self.instructions = []
        self.temp_count = 0
        self.label_count = 0
        self.visit(root_node)
        return "\n".join(self.instructions)

    def visit(self, node):
        if node is None:
            return None
        method = getattr(self, f"visit_{type(node).__name__}", None)
        if method:
            return method(node)
        # nodo desconocido: no tronamos, solo lo marcamos
        self.instructions.append(f"    ; nodo no soportado: {type(node).__name__}")
        return None

    def visit_block(self, stmts):
        for s in stmts or []:
            self.visit(s)

    # ---------- sentencias ----------

    def visit_ProgramNode(self, node):
        self.visit_block(node.statements)

    def visit_DeclNode(self, node):
        # float y;  no genera instruccion, solo int x = 10; genera x = 10
        if node.expr is not None:
            val_addr = self.visit(node.expr)
            if val_addr is not None:
                self.emit(f"{node.var_name} = {val_addr}")

    def visit_AssignNode(self, node):
        val_addr = self.visit(node.expr)
        if val_addr is not None:
            self.emit(f"{node.var_name} = {val_addr}")

    # ---------- expresiones ----------

    def visit_BinOpNode(self, node):
        l_addr = self.visit(node.left)
        r_addr = self.visit(node.right)
        t = self.new_temp()
        self.emit(f"{t} = {l_addr} {node.op} {r_addr}")
        return t

    def visit_LiteralNode(self, node):
        return node.value

    def visit_VarNode(self, node):
        return node.var_name
