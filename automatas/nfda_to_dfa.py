"""
╔══════════════════════════════════════════════════════════════╗
║         NFDA-λ → DFA  |  Convertidor con Teoría de Autómatas ║
╚══════════════════════════════════════════════════════════════╝
Convierte un NFDA con transiciones lambda (ε) a un DFA equivalente.
Muestra: grafo, tupla formal, matriz de transición y lenguaje aceptado.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch
import networkx as nx
from collections import defaultdict, deque
from itertools import product
import textwrap

# ══════════════════════════════════════════════════════
#  CLASE PRINCIPAL: NFDALambda
# ══════════════════════════════════════════════════════
def pausa():
    input("\nPresione ENTER para continuar...\n")


class NFDALambda:
    LAMBDA = 'λ'

    def __init__(self, states, alphabet, transitions, initial, finals):
        """
        states      : set de estados  e.g. {'q0','q1','q2'}
        alphabet    : set de símbolos e.g. {'a','b'}   (NO incluye λ)
        transitions : dict  {estado: {símbolo: set(estados)}}
        initial     : estado inicial  e.g. 'q0'
        finals      : set de estados finales
        """
        self.states      = set(states)
        self.alphabet    = set(alphabet)
        self.transitions = transitions   # {q: {sym: {q1,q2,...}}}
        self.initial     = initial
        self.finals      = set(finals)

    # ── Cierre lambda ────────────────────────────────────
    def lambda_closure(self, states_set):
        """Calcula ε-closure de un conjunto de estados."""
        closure = set(states_set)
        stack   = list(states_set)
        while stack:
            q = stack.pop()
            for dest in self.transitions.get(q, {}).get(self.LAMBDA, set()):
                if dest not in closure:
                    closure.add(dest)
                    stack.append(dest)
        return frozenset(closure)

    def move(self, states_set, symbol):
        """Todos los estados alcanzables desde states_set con symbol."""
        reached = set()
        for q in states_set:
            reached |= self.transitions.get(q, {}).get(symbol, set())
        return frozenset(reached)

    # ── Conversión a DFA ─────────────────────────────────
    def to_dfa(self):
        """Algoritmo de subconjuntos con cierre lambda."""
        start_closure = self.lambda_closure({self.initial})

        dfa_states   = {}   # frozenset → nombre legible
        dfa_trans    = {}   # nombre → {sym: nombre}
        dfa_finals   = set()
        unmarked     = deque([start_closure])
        visited      = {start_closure}

        def name(fs):
            if not fs:
                return '∅'
            parts = sorted(fs)
            return '{' + ','.join(parts) + '}'

        dfa_states[start_closure] = name(start_closure)

        while unmarked:
            current_fs = unmarked.popleft()
            cur_name   = dfa_states[current_fs]
            dfa_trans[cur_name] = {}

            # ¿Es estado final?
            if current_fs & self.finals:
                dfa_finals.add(cur_name)

            for sym in sorted(self.alphabet):
                moved   = self.move(current_fs, sym)
                closure = self.lambda_closure(moved)

                if closure not in dfa_states:
                    dfa_states[closure] = name(closure)
                    if closure not in visited:
                        visited.add(closure)
                        unmarked.append(closure)

                dfa_trans[cur_name][sym] = dfa_states[closure]

        dfa_initial = dfa_states[start_closure]
        return DFA(
            states     = set(dfa_states.values()),
            alphabet   = self.alphabet,
            transitions= dfa_trans,
            initial    = dfa_initial,
            finals     = dfa_finals,
            nfda_ref   = self,
            subset_map = dfa_states,
        )
    pausa()
    # ── Representación de la tupla del NFDA-λ ────────────
    def print_tuple(self):
        print("\n" + "═"*60)
        print("  NFDA-λ : TUPLA FORMAL  M = (Q, Σ, δ, q₀, F)")
        print("═"*60)
        print(f"  Q  (estados)         = {{ {', '.join(sorted(self.states))} }}")
        print(f"  Σ  (alfabeto)        = {{ {', '.join(sorted(self.alphabet))} }}")
        print(f"  q₀ (estado inicial)  = {self.initial}")
        print(f"  F  (estados finales) = {{ {', '.join(sorted(self.finals))} }}")
        print()
        print("  δ  (función de transición):")
        syms = sorted(self.alphabet) + [self.LAMBDA]
        header = f"    {'δ':>8} | " + " | ".join(f"{s:>10}" for s in syms)
        print(header)
        print("    " + "-"*(len(header)-4))
        for q in sorted(self.states):
            row = f"    {q:>8} | "
            cells = []
            for s in syms:
                dest = self.transitions.get(q, {}).get(s, set())
                cells.append(f"{{ {','.join(sorted(dest))} }}" if dest else "  ∅  ")
            row += " | ".join(f"{c:>10}" for c in cells)
            print(row)
        print()

    def print_closures(self):
        print("═"*60)
        print("  CIERRES LAMBDA  ε-closure(q)")
        print("═"*60)
        for q in sorted(self.states):
            cl = self.lambda_closure({q})
            print(f"  ε-closure({q}) = {{ {', '.join(sorted(cl))} }}")
        print()

    pausa()    


# ══════════════════════════════════════════════════════
#  CLASE DFA
# ══════════════════════════════════════════════════════

class DFA:
    def __init__(self, states, alphabet, transitions, initial, finals,
                 nfda_ref=None, subset_map=None):
        self.states      = set(states)
        self.alphabet    = set(alphabet)
        self.transitions = transitions
        self.initial     = initial
        self.finals      = set(finals)
        self.nfda_ref    = nfda_ref
        self.subset_map  = subset_map

    def accepts(self, word):
        state = self.initial
        for ch in word:
            state = self.transitions.get(state, {}).get(ch, '∅')
        return state in self.finals

    # ── Tupla DFA ────────────────────────────────────────
    def print_tuple(self):
        print("═"*60)
        print("  DFA EQUIVALENTE : TUPLA FORMAL  M' = (Q', Σ, δ', q₀', F')")
        print("═"*60)
        print(f"  Q' (estados)         = {{ {', '.join(sorted(self.states))} }}")
        print(f"  Σ  (alfabeto)        = {{ {', '.join(sorted(self.alphabet))} }}")
        print(f"  q₀'(estado inicial)  = {self.initial}")
        print(f"  F' (estados finales) = {{ {', '.join(sorted(self.finals))} }}")
        print()

    # ── Matriz de transición ─────────────────────────────
    def print_matrix(self):
        print("═"*60)
        print("  MATRIZ DE TRANSICIÓN DEL DFA")
        print("═"*60)
        syms    = sorted(self.alphabet)
        states  = sorted(self.states)
        col_w   = max(len(s) for s in states + syms + ['Estado']) + 2

        header = f"  {'Estado':>{col_w}} | " + " | ".join(f"{s:>{col_w}}" for s in syms)
        print(header)
        print("  " + "-"*(len(header)-2))
        for q in states:
            marker = "→ " if q == self.initial else "  "
            marker += "* " if q in self.finals else "  "
            row = f"  {marker}{q:>{col_w-4}} | "
            cells = []
            for s in syms:
                dest = self.transitions.get(q, {}).get(s, '∅')
                cells.append(f"{dest:>{col_w}}")
            row += " | ".join(cells)
            print(row)
        print()
        print("  Leyenda: → estado inicial  |  * estado final")
        print()

    # ── Lenguaje (muestra cadenas hasta longitud max_len) ─
    def describe_language(self, max_len=5):
        print("═"*60)
        print(f"  LENGUAJE RECONOCIDO  L(M)  (cadenas de longitud ≤ {max_len})")
        print("═"*60)
        accepted = []
        syms     = sorted(self.alphabet)
        # BFS sobre cadenas
        queue = deque([''])
        visited_words = set([''])
        while queue:
            word = queue.popleft()
            if self.accepts(word):
                accepted.append(f'"{word}"' if word else '"ε"')
            if len(word) < max_len:
                for s in syms:
                    nw = word + s
                    if nw not in visited_words:
                        visited_words.add(nw)
                        queue.append(nw)

        if accepted:
            lines = textwrap.wrap(', '.join(accepted), width=55)
            for ln in lines:
                print(f"  {ln}")
        else:
            print("  ∅  (no acepta ninguna cadena en ese rango)")
        print()


# ══════════════════════════════════════════════════════
#  GRAFICACIÓN
# ══════════════════════════════════════════════════════

PALETTE = {
    'bg'       : '#0d1117',
    'node'     : '#1f2937',
    'node_init': '#1e3a5f',
    'node_fin' : '#1a3a2a',
    'node_both': '#2d2a1a',
    'edge'     : '#4b5563',
    'label'    : '#e5e7eb',
    'accent1'  : '#60a5fa',
    'accent2'  : '#34d399',
    'accent3'  : '#fbbf24',
    'title'    : '#f9fafb',
    'grid'     : '#1f2937',
}


def _layout(G, states, initial, finals):
    """Layout circular con estado inicial a la izquierda."""
    nodes  = list(states)
    pos    = nx.spring_layout(G, seed=42, k=2.5)
    return pos


def _draw_automaton(ax, states, alphabet, transitions, initial, finals,
                    title, is_nfda=False, lambda_sym='λ'):
    ax.set_facecolor(PALETTE['bg'])
    ax.set_title(title, color=PALETTE['title'], fontsize=13, fontweight='bold', pad=12)
    ax.axis('off')

    G = nx.MultiDiGraph()
    G.add_nodes_from(states)

    # Agrupar etiquetas de transiciones paralelas
    edge_labels = defaultdict(list)
    for q, trans in transitions.items():
        for sym, dests in trans.items():
            if isinstance(dests, set):
                for d in dests:
                    edge_labels[(q, d)].append(sym)
            else:
                edge_labels[(q, dests)].append(sym)

    for (u, v), syms in edge_labels.items():
        G.add_edge(u, v)

    pos = nx.spring_layout(G, seed=7, k=3.0)

    # Colores de nodos
    node_colors = []
    for n in G.nodes():
        if n == initial and n in finals:
            node_colors.append(PALETTE['node_both'])
        elif n == initial:
            node_colors.append(PALETTE['node_init'])
        elif n in finals:
            node_colors.append(PALETTE['node_fin'])
        else:
            node_colors.append(PALETTE['node'])

    nx.draw_networkx_nodes(G, pos, ax=ax,
                           node_color=node_colors,
                           node_size=1800,
                           linewidths=2,
                           edgecolors=[PALETTE['accent1'] if n == initial
                                        else PALETTE['accent2'] if n in finals
                                        else PALETTE['edge']
                                        for n in G.nodes()])

    # Doble círculo para estados finales
    finals_in_graph = [n for n in G.nodes() if n in finals]
    if finals_in_graph:
        nx.draw_networkx_nodes(G, pos, ax=ax,
                               nodelist=finals_in_graph,
                               node_color='none',
                               node_size=2400,
                               linewidths=1.5,
                               edgecolors=PALETTE['accent2'])

    nx.draw_networkx_labels(G, pos, ax=ax,
                            font_color=PALETTE['label'],
                            font_size=9, font_weight='bold')

    # Aristas con curvatura para lazos y paralelas
    drawn = defaultdict(int)
    for (u, v), syms in edge_labels.items():
        label = ', '.join(sorted(syms))
        drawn[(u, v)] += 1
        rad = 0.0
        if u == v:
            rad = 0.6
        elif drawn[(v, u)] > 0:
            rad = 0.35

        nx.draw_networkx_edges(G, pos, ax=ax,
                               edgelist=[(u, v)],
                               edge_color=PALETTE['accent1'] if lambda_sym in syms else PALETTE['edge'],
                               arrows=True,
                               arrowsize=18,
                               connectionstyle=f'arc3,rad={rad}',
                               width=1.8,
                               min_source_margin=20,
                               min_target_margin=20)

        # Etiqueta de arista
        if u == v:
            x, y = pos[u]
            ax.text(x, y + 0.28, label,
                    ha='center', va='center', fontsize=8,
                    color=PALETTE['accent3'],
                    bbox=dict(boxstyle='round,pad=0.2', fc=PALETTE['bg'], ec='none', alpha=0.8))
        else:
            mx = (pos[u][0] + pos[v][0]) / 2
            my = (pos[u][1] + pos[v][1]) / 2
            # Desplazar perpendicular para aristas curvas
            if rad != 0.0:
                dx = pos[v][1] - pos[u][1]
                dy = pos[u][0] - pos[v][0]
                norm = (dx**2 + dy**2)**0.5 or 1
                mx += rad * 0.4 * dx / norm
                my += rad * 0.4 * dy / norm
            ax.text(mx, my, label,
                    ha='center', va='center', fontsize=8,
                    color=PALETTE['accent3'],
                    bbox=dict(boxstyle='round,pad=0.2', fc=PALETTE['bg'], ec='none', alpha=0.8))

    # Flecha de entrada al estado inicial
    ix, iy = pos[initial]
    ax.annotate('', xy=(ix, iy),
                xytext=(ix - 0.35, iy),
                arrowprops=dict(arrowstyle='->', color=PALETTE['accent1'],
                                lw=2.0))
    ax.text(ix - 0.42, iy, 'start', ha='right', va='center',
            fontsize=8, color=PALETTE['accent1'])

    # Leyenda
    patches = [
        mpatches.Patch(color=PALETTE['node_init'], label='Estado inicial'),
        mpatches.Patch(color=PALETTE['node_fin'],  label='Estado final'),
        mpatches.Patch(color=PALETTE['node_both'], label='Inicial + final'),
    ]
    ax.legend(handles=patches, loc='lower right', fontsize=7,
              facecolor=PALETTE['bg'], edgecolor=PALETTE['edge'],
              labelcolor=PALETTE['label'])


def plot_automata(nfda: NFDALambda, dfa: DFA, filename='automata.png'):
    fig, axes = plt.subplots(1, 2, figsize=(18, 8))
    fig.patch.set_facecolor(PALETTE['bg'])

    # ── NFDA-λ ──
    nfda_trans_flat = {}
    for q, tsym in nfda.transitions.items():
        nfda_trans_flat[q] = tsym

    pausa()    

    _draw_automaton(
        axes[0],
        states      = nfda.states,
        alphabet    = nfda.alphabet | {NFDALambda.LAMBDA},
        transitions = nfda_trans_flat,
        initial     = nfda.initial,
        finals      = nfda.finals,
        title       = 'NFDA-λ  (autómata original)',
        is_nfda     = True,
        lambda_sym  = NFDALambda.LAMBDA,

    )

    # ── DFA ──
    _draw_automaton(
        axes[1],
        states      = dfa.states,
        alphabet    = dfa.alphabet,
        transitions = dfa.transitions,
        initial     = dfa.initial,
        finals      = dfa.finals,
        title       = 'DFA equivalente  (construcción de subconjuntos)',
    )

    fig.suptitle('Conversión NFDA-λ → DFA',
                 fontsize=16, fontweight='bold',
                 color=PALETTE['title'], y=1.01)
    plt.tight_layout()
    plt.savefig(filename, dpi=150, bbox_inches='tight',
                facecolor=PALETTE['bg'])
    plt.close()
    print(f"  [✓] Grafo guardado en: {filename}")


# ══════════════════════════════════════════════════════
#  EJEMPLOS PREDEFINIDOS
# ══════════════════════════════════════════════════════

def ejemplo_1():
    """NFDA-λ clásico: acepta (a|b)*abb"""
    print("\n" + "█"*60)
    print("  EJEMPLO 1 — Lenguaje: cadenas que terminan en 'abb'")
    print("█"*60)
    L = NFDALambda.LAMBDA
    states  = {'q0','q1','q2','q3'}
    alpha   = {'a','b'}
    trans   = {
        'q0': {'a': {'q0','q1'}, 'b': {'q0'}},
        'q1': {'b': {'q2'}},
        'q2': {'b': {'q3'}},
        'q3': {},
    }
    return NFDALambda(states, alpha, trans, 'q0', {'q3'})


def ejemplo_2():
    """NFDA-λ con transiciones lambda: acepta a* | b*"""
    print("\n" + "█"*60)
    print("  EJEMPLO 2 — Lenguaje: a* ∪ b*  (con transiciones λ)")
    print("█"*60)
    L = NFDALambda.LAMBDA
    states  = {'q0','q1','q2'}
    alpha   = {'a','b'}
    trans   = {
        'q0': {L: {'q1','q2'}},
        'q1': {'a': {'q1'}},
        'q2': {'b': {'q2'}},
    }
    return NFDALambda(states, alpha, trans, 'q0', {'q0','q1','q2'})


def ejemplo_3():
    """NFDA-λ: acepta cadenas con número par de a's o par de b's"""
    print("\n" + "█"*60)
    print("  EJEMPLO 3 — Lenguaje: par de a's XOR par de b's  (λ-trans)")
    print("█"*60)
    L = NFDALambda.LAMBDA
    states  = {'q0','q1','q2','q3','q4'}
    alpha   = {'a','b'}
    trans   = {
        'q0': {L: {'q1','q3'}},
        'q1': {'a': {'q2'}},
        'q2': {'a': {'q1'}},
        'q3': {'b': {'q4'}},
        'q4': {'b': {'q3'}},
    }
    return NFDALambda(states, alpha, trans, 'q0', {'q1','q3'})


# ══════════════════════════════════════════════════════
#  MODO INTERACTIVO: ingresar NFDA a mano
# ══════════════════════════════════════════════════════

def ingresar_nfda_manual():
    L = NFDALambda.LAMBDA
    print("\n" + "═"*60)
    print("  INGRESO MANUAL DE NFDA-λ")
    print("═"*60)
    states_in = input("  Estados (separados por coma, ej: q0,q1,q2): ").strip().split(',')
    states    = {s.strip() for s in states_in}
    alpha_in  = input("  Alfabeto sin λ (ej: a,b): ").strip().split(',')
    alphabet  = {s.strip() for s in alpha_in}
    initial   = input("  Estado inicial: ").strip()
    finals_in = input("  Estados finales (ej: q2,q3): ").strip().split(',')
    finals    = {s.strip() for s in finals_in}

    print(f"  Ingresa transiciones. Símbolos disponibles: {sorted(alphabet)} + λ")
    print("  Formato: estado,simbolo,destino1 destino2 ...  (enter para saltar)")
    trans = {q: {} for q in states}
    syms  = sorted(alphabet) + [L]
    for q in sorted(states):
        for s in syms:
            raw = input(f"    δ({q}, {'λ' if s==L else s}) = ").strip()
            if raw:
                dests = {d.strip() for d in raw.split() if d.strip()}
                trans[q][s] = dests

    return NFDALambda(states, alphabet, trans, initial, finals)


# ══════════════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════════════

def run(nfda: NFDALambda, img_name: str):
    # Tupla NFDA
    nfda.print_tuple()
    nfda.print_closures()

    # Conversión
    print("═"*60)
    print("  CONSTRUYENDO DFA  (algoritmo de subconjuntos + ε-closure)…")
    print("═"*60)
    dfa = nfda.to_dfa()
    print(f"  Estados DFA generados: {len(dfa.states)}")
    print(f"  Estados finales DFA  : {len(dfa.finals)}")
    print()

    # Tupla DFA
    dfa.print_tuple()

    # Matriz de transición
    dfa.print_matrix()

    # Lenguaje
    dfa.describe_language(max_len=6)

    # Grafo
    plot_automata(nfda, dfa, img_name)
    return dfa


def main():
    print()
    print("╔══════════════════════════════════════════════════════╗")
    print("║   CONVERTIDOR  NFDA-λ  →  DFA                       ║")
    print("║   Teoría de Autómatas y Lenguajes Formales           ║")
    print("╚══════════════════════════════════════════════════════╝")
    print()
    print("  Selecciona una opción:")
    print("  [1] Ejemplo 1 — cadenas que terminan en 'abb'")
    print("  [2] Ejemplo 2 — a* ∪ b*  (transiciones λ)")
    print("  [3] Ejemplo 3 — par de a's ó par de b's  (λ)")
    print("  [4] Ingresar NFDA manualmente")
    print()
    op = input("  Opción [1-4, default=1]: ").strip() or '1'

    nfda_map = {'1': ejemplo_1, '2': ejemplo_2, '3': ejemplo_3}
    img_map  = {'1': 'automata_ej1.png', '2': 'automata_ej2.png',
                '3': 'automata_ej3.png', '4': 'automata_manual.png'}

    if op in nfda_map:
        nfda = nfda_map[op]()
    elif op == '4':
        nfda = ingresar_nfda_manual()
    else:
        print("  Opción inválida, usando ejemplo 1.")
        nfda = ejemplo_1()
        op   = '1'

    img = img_map.get(op, 'automata.png')
    dfa = run(nfda, img)

    # Prueba de cadenas
    print("═"*60)
    print("  PRUEBA DE CADENAS (escribe cadenas para probar, 'salir' para terminar)")
    print("═"*60)
    while True:
        w = input("  Cadena (ε = vacía, enter=vacía): ").strip()
        if w.lower() in ('salir', 'exit', 'q'):
            break
        result = dfa.accepts(w)
        sym = "✓ ACEPTADA" if result else "✗ RECHAZADA"
        print(f"  \"{w if w else 'ε'}\"  →  {sym}\n")

    print("\n  ¡Fin del programa! Grafo guardado como PNG.\n")


if __name__ == '__main__':
    main()
