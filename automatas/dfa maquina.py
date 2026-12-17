import networkx as nx
import matplotlib.pyplot as plt

class Node:
    def __init__(self, val):
        self.val = val
        self.links = []

    def add_link(self, link):
        self.links.append(link)

    def __str__(self):
        node = "(%s):\n" % self.val
        for link in self.links:
            node += "\t" + str(link) + "\n"
        return node

    def __add__(self, other):
        return str(self) + other

    def __radd__(self, other):
        return other + str(self)

    def equals(self, node):
        if not node: return False
        ok = (self.val == node.val)
        if len(self.links) == len(node.links):
            for i in range(len(self.links)):
                ok = ok and (self.links[i].etiquette == node.links[i].etiquette)
            return ok
        else:
            return False


class Link:
    def __init__(self, from_node, etiquette, to_node):
        self.from_node = from_node
        self.etiquette = etiquette
        self.to_node = to_node

    def __str__(self):
        return "(%s --%s--> %s)" % (self.from_node.val, self.etiquette, self.to_node.val)

    def __add__(self, other):
        return str(self) + other

    def __radd__(self, other):
        return other + str(self)

    def equals(self, link):
        return (self.from_node == link.from_node) and \
               (self.etiquette == link.etiquette) and \
               (self.to_node == link.to_node)


class Automata:
    def __init__(self, initial_node, nodes, terminal_nodes):
        self.initial_node = initial_node
        self.nodes = nodes
        if isinstance(terminal_nodes, list):
            self.terminal_nodes = terminal_nodes
        else:
            self.terminal_nodes = [terminal_nodes]

    def get_next_node(self, current_node, etiquette):
        for link in current_node.links:
            if link.etiquette == etiquette:
                return link.to_node
        return None

    def accepts(self, string):
        node = self.initial_node
        for character in string:
            node = self.get_next_node(node, character)
            if node is None:
                return False

        for tn in self.terminal_nodes:
            if tn.equals(node):
                return True
        return False

    # ==============================
    # MATRIZ DE TRANSICIÓN
    # ==============================
    def get_transition_matrix(self):
        matrix = {}
        for node in self.nodes:
            matrix[node.val] = {}
            for link in node.links:
                matrix[node.val][link.etiquette] = link.to_node.val
        return matrix

    def print_transition_matrix(self):
        matrix = self.get_transition_matrix()

        symbols = set()
        for transitions in matrix.values():
            symbols.update(transitions.keys())
        symbols = sorted(symbols)

        print("\n--- MATRIZ DE TRANSICIÓN ---")
        header = "Estado\t" + "\t".join(symbols)
        print(header)

        for state in sorted(matrix.keys(), key=lambda x: int(x.replace('¢', ''))):
            row = state
            for sym in symbols:
                next_state = matrix[state].get(sym, "-")
                row += "\t" + next_state
            print(row)

    # ==============================
    # VISUALIZACIÓN
    # ==============================
    def visualize(self):
        G = nx.MultiDiGraph()

        for node in self.nodes:
            label = node.val
            if node.equals(self.initial_node):
                label += "\n[INICIO]"

            for tn in self.terminal_nodes:
                if tn.equals(node):
                    label += "\n[FIN]"
                    break

            G.add_node(node.val, display_label=label)

            for link in node.links:
                G.add_edge(link.from_node.val, link.to_node.val, label=link.etiquette)

        plt.figure(figsize=(12, 8))
        pos = nx.spring_layout(G, seed=42)

        nx.draw_networkx_nodes(G, pos, node_size=2500, node_color="lightblue", edgecolors="black")

        node_labels = nx.get_node_attributes(G, 'display_label')
        nx.draw_networkx_labels(G, pos, labels=node_labels, font_size=9)

        nx.draw_networkx_edges(G, pos, arrowstyle='->', arrowsize=25,
                               edge_color="gray", connectionstyle='arc3, rad = 0.1')

        edge_labels = {(u, v): d['label'] for u, v, d in G.edges(data=True)}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels,
                                    font_color='darkred')

        plt.title("Autómata de la Máquina Expendedora")
        plt.axis('off')
        plt.tight_layout()
        plt.show()

    def __str__(self):
        automata = "Initial node: %s\nTerminal nodes: " % self.initial_node.val
        automata += ", ".join([tn.val for tn in self.terminal_nodes]) + "\n"
        for node in self.nodes:
            automata += str(node)
        return automata


# ==============================
# CREACIÓN DEL AUTÓMATA
# ==============================
def crear_automata_expendedora():
    coin_values = {'n': 5, 'd': 10, 'q': 25}
    estados_val = list(range(0, 51, 5))

    nodos = {val: Node(str(val) + '¢') for val in estados_val}

    for val in estados_val:
        for sym, inc in coin_values.items():
            nuevo_val = val + inc
            if nuevo_val > 50:
                nuevo_val = 50

            link = Link(nodos[val], sym, nodos[nuevo_val])
            nodos[val].add_link(link)

    initial = nodos[0]
    terminal_nodes = [nodos[val] for val in estados_val if val >= 30]
    nodes_list = list(nodos.values())

    return Automata(initial, nodes_list, terminal_nodes)


# ==============================
# MAIN
# ==============================
if __name__ == '__main__':
    a = crear_automata_expendedora()

    print("--- Autómata de la Máquina Expendedora ---")
    print(a)

    # MATRIZ DE TRANSICIÓN
    a.print_transition_matrix()

    # PRUEBAS
    pruebas = [
        "ndq",
        "nnnnnn",
        "q",
        "ddd",
        "nndq",
        "nnn",
    ]

    print("\n--- PRUEBAS ---")
    for s in pruebas:
        print("Cadena:", s, "-> Aceptada?", a.accepts(s))

    # VISUALIZACIÓN
    print("\nGenerando representación visual...")
    a.visualize()