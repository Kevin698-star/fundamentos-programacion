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
                # Comparamos las etiquetas de los links para simplificar la igualdad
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
    def __init__(self, initial_node, nodes, terminal_node):
        self.initial_node = initial_node
        self.nodes = nodes
        self.terminal_node = terminal_node

    def get_next_node(self, current_node, etiquette):
        for link in current_node.links:
            if link.etiquette == etiquette:
                return link.to_node
        return None

    def accepts(self, string):
        node = self.initial_node
        for character in string:
            node = self.get_next_node(node, character)
            if node is None: return False
        return self.terminal_node.equals(node)

    def visualize(self):
        """Genera una ventana con la representación gráfica del autómata."""
        G = nx.MultiDiGraph()

        # Configurar nodos y etiquetas especiales
        for node in self.nodes:
            label = node.val
            if node.equals(self.initial_node):
                label += "\n[INICIO]"
            if node.equals(self.terminal_node):
                label += "\n[FIN]"
            
            G.add_node(node.val, display_label=label)
            
            for link in node.links:
                G.add_edge(link.from_node.val, link.to_node.val, label=link.etiquette)

        # Dibujado del grafo
        plt.figure(figsize=(10, 7))
        pos = nx.spring_layout(G, seed=42) # Seed para que el layout sea consistente

        # Dibujar nodos
        nx.draw_networkx_nodes(G, pos, node_size=2500, node_color="lightblue", edgecolors="black")
        
        # Dibujar etiquetas de nodos
        node_labels = nx.get_node_attributes(G, 'display_label')
        nx.draw_networkx_labels(G, pos, labels=node_labels, font_size=9, font_family="sans-serif")

        # Dibujar aristas con flechas
        nx.draw_networkx_edges(G, pos, arrowstyle='->', arrowsize=25, edge_color="gray", connectionstyle='arc3, rad = 0.1')

        # Dibujar etiquetas de las transiciones
        edge_labels = {(u, v): d['label'] for u, v, d in G.edges(data=True)}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='darkred', font_weight='bold')

        plt.title("Grafo del Autómata Finito")
        plt.axis('off')
        plt.tight_layout()
        plt.show()

    def __str__(self):
        automata = "Initial node: %s\nTerminal node: %s\n" % (self.initial_node.val, self.terminal_node.val)
        for node in self.nodes:
            automata += str(node)
        return automata

if __name__ == '__main__':
    # Definición de Nodos
    s0 = Node("s0")
    s1 = Node("s1")
    s2 = Node("s2")

    # Definición y asignación de Links
    s0.add_link(Link(s0, '0', s0))
    s0.add_link(Link(s0, '1', s1))
    s1.add_link(Link(s1, '0', s2))
    s1.add_link(Link(s1, '1', s0))
    s2.add_link(Link(s2, '0', s1))
    s2.add_link(Link(s2, '1', s2))

    # Creación del Autómata (Estado inicial, lista de nodos, estado de aceptación)
    a = Automata(s0, [s0, s1, s2], s0)

    # Pruebas por consola
    print("--- Estado del Autómata ---")
    print(a)
    print("¿Acepta '1011101'?:", a.accepts('1011101')) # True
    print("¿Acepta '10111011'?:", a.accepts('10111011')) # False

    # Mostrar Grafo
    print("\nGenerando representación visual...")
    a.visualize()