# ast_visualizer.py
# Convierte el AST en una imagen PNG con graphviz (Pareja 3 / Integrante 5).
import os
import graphviz


class ASTVisualizer:
    def __init__(self):
        self.dot = graphviz.Digraph(format="png")
        self.dot.attr("graph", rankdir="TB", nodesep="0.3", ranksep="0.4")
        self.dot.attr("node", shape="box", style="rounded,filled",
                      fillcolor="#EEF2FF", color="#002B7A", fontname="Helvetica", fontsize="11")
        self.dot.attr("edge", fontname="Helvetica", fontsize="9")
        self.counter = 0

    def render(self, root_node, filename="ast_tree", carpeta="ast_imagenes"):
        os.makedirs(carpeta, exist_ok=True)
        self._add_node(root_node)
        ruta = os.path.join(carpeta, filename)
        output_path = self.dot.render(filename=ruta, cleanup=True)
        return output_path  # ej. ast_imagenes/ast_tree.png

    def _add_node(self, node):
        node_id = f"node_{self.counter}"
        self.counter += 1

        if type(node).__name__ == "ErrorNode":
            self.dot.node(node_id, node.etiqueta(), fillcolor="#FFE5E5", color="#B00020")
        else:
            self.dot.node(node_id, node.etiqueta())

        for nombre, hijo in node.children():
            if hijo is None:
                continue
            child_id = self._add_node(hijo)
            self.dot.edge(node_id, child_id, label=nombre)
        return node_id


def render_ast_image(ast, filename="ast_tree", carpeta="ast_imagenes"):
    # funcion que se le paso a la Pareja 1 para depurar (hito H3)
    return ASTVisualizer().render(ast, filename, carpeta)
