"""
╔══════════════════════════════════════════════════════════════╗
║         DFA  →  NFDA-λ  |  Convertidor con Teoría de Autómatas ║
╚══════════════════════════════════════════════════════════════╝
Convierte un DFA a un NFDA-λ equivalente (con transiciones épsilon).
La conversión se basa en:
  1. Todo DFA es trivialmente un NFDA-λ (sin no-determinismo ni λ).
  2. Se enriquece añadiendo estados intermedios con λ-transiciones
     para ilustrar la estructura NFDA-λ de forma pedagógica:
     - Se crea un nuevo estado inicial q_init con λ → estado_inicial_DFA.
     - Para cada estado final se agrega un estado sumidero final q_final
       con λ-transiciones desde cada estado final original.
  3. La clase DFA permite verificar aceptación.
  4. La clase NFDALambda representa el resultado con cierre-λ, tupla
     formal, matriz de transición y enumeración del lenguaje aceptado.

Muestra: tupla formal, cierres-λ, matriz de transición,
         lenguaje aceptado y gráfico comparativo DFA / NFDA-λ.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx
from collections import defaultdict, deque
import textwrap


# ══════════════════════════════════════════════════════
#  CLASE DFA (autómata de entrada)
# ══════════════════════════════════════════════════════

class DFA:
    def __init__(self, states, alphabet, transitions, initial, finals):
        """
        states      : set de estados              e.g. {'q0','q1','q2'}
        alphabet    : set de símbolos             e.g. {'a','b'}
        transitions : dict {estado: {símbolo: estado_destino}}
        initial     : estado inicial
        finals      : set de estados finales
        """
        self.states      = set(states)
        self.alphabet    = set(alphabet)
        self.transitions = transitions   # {q: {sym: q_dest}}
        self.initial     = initial
        self.finals      = set(finals)

    def accepts(self, word):
        state = self.initial
        for ch in word:
            state = self.transitions.get(state, {}).get(ch)
            if state is None:
                return False
        return state in self.finals

    def print_tuple(self):
        print("\n" + "═"*60)
        print("  DFA : TUPLA FORMAL  M = (Q, Σ, δ, q₀, F)")
        print("═"*60)
        print(f"  Q  (estados)         = {{ {', '.join(sorted(self.states))} }}")
        print(f"  Σ  (alfabeto)        = {{ {', '.join(sorted(self.alphabet))} }}")
        print(f"  q₀ (estado inicial)  = {self.initial}")
        print(f"  F  (estados finales) = {{ {', '.join(sorted(self.finals))} }}")
        print()
        syms   = sorted(self.alphabet)
        states = sorted(self.states)
        col_w  = max(len(s) for s in states + syms + ['Estado']) + 2

        print("  δ  (función de transición):")
        header = f"    {'Estado':>{col_w}} | " + " | ".join(f"{s:>{col_w}}" for s in syms)
        print(header)
        print("    " + "-"*(len(header)-4))
        for q in states:
            marker = "→ " if q == self.initial else "  "
            marker += "* " if q in self.finals else "  "
            row = f"    {marker}{q:>{col_w-4}} | "
            cells = []
            for s in syms:
                dest = self.transitions.get(q, {}).get(s, '∅')
                cells.append(f"{dest:>{col_w}}")
            row += " | ".join(cells)
            print(row)
        print()
        print("  Leyenda: → estado inicial  |  * estado final\n")


# ══════════════════════════════════════════════════════
#  CLASE NFDALambda (autómata resultado)
# ══════════════════════════════════════════════════════

class NFDALambda:
    LAMBDA = 'λ'

    def __init__(self, states, alphabet, transitions, initial, finals):
        """
        transitions : dict {estado: {símbolo: set(estados)}}
                      El símbolo λ se usa para transiciones épsilon.
        """
        self.states      = set(states)
        self.alphabet    = set(alphabet)          # NO incluye λ
        self.transitions = transitions
        self.initial     = initial
        self.finals      = set(finals)

    # ── Cierre-λ ─────────────────────────────────────
    def lambda_closure(self, states_set):
        """ε-closure de un conjunto de estados."""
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
        reached = set()
        for q in states_set:
            reached |= self.transitions.get(q, {}).get(symbol, set())
        return frozenset(reached)

    def accepts(self, word):
        """Simula el NFDA-λ sobre una cadena."""
        current = self.lambda_closure({self.initial})
        for ch in word:
            current = self.lambda_closure(self.move(current, ch))
        return bool(current & self.finals)

    # ── Tupla formal ──────────────────────────────────
    def print_tuple(self):
        print("═"*60)
        print("  NFDA-λ RESULTANTE : TUPLA FORMAL  M' = (Q', Σ, δ', q₀', F')")
        print("═"*60)
        print(f"  Q' (estados)         = {{ {', '.join(sorted(self.states))} }}")
        print(f"  Σ  (alfabeto)        = {{ {', '.join(sorted(self.alphabet))} }}")
        print(f"  q₀'(estado inicial)  = {self.initial}")
        print(f"  F' (estados finales) = {{ {', '.join(sorted(self.finals))} }}")
        print()
        syms = sorted(self.alphabet) + [self.LAMBDA]
        print("  δ'  (función de transición):")
        header = f"    {'δ':>8} | " + " | ".join(f"{s:>12}" for s in syms)
        print(header)
        print("    " + "-"*(len(header)-4))
        for q in sorted(self.states):
            row = f"    {q:>8} | "
            cells = []
            for s in syms:
                dest = self.transitions.get(q, {}).get(s, set())
                cells.append(f"{{ {','.join(sorted(dest))} }}" if dest else "     ∅     ")
            row += " | ".join(f"{c:>12}" for c in cells)
            print(row)
        print()

    # ── Cierres-λ ─────────────────────────────────────
    def print_closures(self):
        print("═"*60)
        print("  CIERRES LAMBDA  ε-closure(q)")
        print("═"*60)
        for q in sorted(self.states):
            cl = self.lambda_closure({q})
            print(f"  ε-closure({q}) = {{ {', '.join(sorted(cl))} }}")
        print()

    # ── Lenguaje aceptado ─────────────────────────────
    def describe_language(self, max_len=5):
        print("═"*60)
        print(f"  LENGUAJE RECONOCIDO  L(M')  (cadenas de longitud ≤ {max_len})")
        print("═"*60)
        accepted = []
        syms     = sorted(self.alphabet)
        queue    = deque([''])
        visited  = {''}
        while queue:
            word = queue.popleft()
            if self.accepts(word):
                accepted.append(f'"{word}"' if word else '"ε"')
            if len(word) < max_len:
                for s in syms:
                    nw = word + s
                    if nw not in visited:
                        visited.add(nw)
                        queue.append(nw)
        if accepted:
            lines = textwrap.wrap(', '.join(accepted), width=55)
            for ln in lines:
                print(f"  {ln}")
        else:
            print("  ∅  (no acepta ninguna cadena en ese rango)")
        print()


# ══════════════════════════════════════════════════════
#  ALGORITMO DE CONVERSIÓN  DFA → NFDA-λ
# ══════════════════════════════════════════════════════

def dfa_to_nfda_lambda(dfa: DFA) -> NFDALambda:
    """
    Estrategia pedagógica:
      1. Todos los estados y transiciones del DFA se conservan
         (un DFA es un caso especial de NFDA-λ).
      2. Se agrega un nuevo estado inicial 'q_init' con una
         λ-transición hacia el estado inicial del DFA.
         → Ilustra el uso de λ en el arranque del autómata.
      3. Se agrega un nuevo estado final unificado 'q_final'
         con λ-transiciones desde cada estado final del DFA.
         → Ilustra el patrón "sumidero final con λ" muy común
           en construcciones de NFDA-λ (p.ej., concatenación).
      4. Los estados finales originales dejan de ser finales;
         solo 'q_final' lo es.

    El NFDA-λ resultante reconoce exactamente el mismo lenguaje
    que el DFA original (se puede verificar con accepts()).
    """
    L = NFDALambda.LAMBDA

    NEW_INIT  = 'q_init'
    NEW_FINAL = 'q_final'

    # Asegurar nombres únicos si el DFA ya los usa
    while NEW_INIT in dfa.states:
        NEW_INIT = NEW_INIT + "'"
    while NEW_FINAL in dfa.states or NEW_FINAL == NEW_INIT:
        NEW_FINAL = NEW_FINAL + "'"

    new_states = set(dfa.states) | {NEW_INIT, NEW_FINAL}

    # Copiar transiciones del DFA (destinos como conjuntos)
    trans = {}
    for q in dfa.states:
        trans[q] = {}
        for sym, dest in dfa.transitions.get(q, {}).items():
            trans[q][sym] = {dest}

    # λ-transición: nuevo inicial → inicial DFA
    trans[NEW_INIT] = {L: {dfa.initial}}

    # λ-transiciones: estados finales DFA → nuevo final
    for f in dfa.finals:
        trans[f][L] = {NEW_FINAL}

    # Estado final sumidero (sin transiciones salientes)
    trans[NEW_FINAL] = {}

    return NFDALambda(
        states      = new_states,
        alphabet    = dfa.alphabet,
        transitions = trans,
        initial     = NEW_INIT,
        finals      = {NEW_FINAL},
    )


# ══════════════════════════════════════════════════════
#  GRÁFICACIÓN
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
}


def _draw_automaton(ax, states, alphabet, transitions, initial, finals,
                    title, lambda_sym='λ'):
    ax.set_facecolor(PALETTE['bg'])
    ax.set_title(title, color=PALETTE['title'], fontsize=12,
                 fontweight='bold', pad=12)
    ax.axis('off')

    G = nx.MultiDiGraph()
    G.add_nodes_from(states)

    # Agrupar etiquetas de aristas paralelas
    edge_labels = defaultdict(list)
    for q, trans in transitions.items():
        for sym, dests in trans.items():
            targets = dests if isinstance(dests, set) else {dests}
            for d in targets:
                edge_labels[(q, d)].append(sym)

    for (u, v) in edge_labels:
        G.add_edge(u, v)

    pos = nx.spring_layout(G, seed=7, k=3.0)

    # Colores de nodos
    node_colors, edge_colors_nodes = [], []
    for n in G.nodes():
        is_init  = (n == initial)
        is_final = (n in finals)
        if is_init and is_final:
            node_colors.append(PALETTE['node_both'])
            edge_colors_nodes.append(PALETTE['accent3'])
        elif is_init:
            node_colors.append(PALETTE['node_init'])
            edge_colors_nodes.append(PALETTE['accent1'])
        elif is_final:
            node_colors.append(PALETTE['node_fin'])
            edge_colors_nodes.append(PALETTE['accent2'])
        else:
            node_colors.append(PALETTE['node'])
            edge_colors_nodes.append(PALETTE['edge'])

    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors,
                           node_size=1800, linewidths=2,
                           edgecolors=edge_colors_nodes)

    # Doble círculo estados finales
    finals_nodes = [n for n in G.nodes() if n in finals]
    if finals_nodes:
        nx.draw_networkx_nodes(G, pos, ax=ax, nodelist=finals_nodes,
                               node_color='none', node_size=2400,
                               linewidths=1.5,
                               edgecolors=PALETTE['accent2'])

    nx.draw_networkx_labels(G, pos, ax=ax, font_color=PALETTE['label'],
                            font_size=8, font_weight='bold')

    # Aristas
    drawn = defaultdict(int)
    for (u, v), syms in edge_labels.items():
        label = ', '.join(sorted(syms))
        drawn[(u, v)] += 1
        rad = 0.0
        if u == v:
            rad = 0.6
        elif drawn[(v, u)] > 0:
            rad = 0.35

        is_lambda_edge = lambda_sym in syms
        nx.draw_networkx_edges(
            G, pos, ax=ax, edgelist=[(u, v)],
            edge_color=PALETTE['accent2'] if is_lambda_edge else PALETTE['accent1'],
            arrows=True, arrowsize=18,
            connectionstyle=f'arc3,rad={rad}',
            width=2.0 if is_lambda_edge else 1.6,
            min_source_margin=20, min_target_margin=20,
        )

        # Posición de la etiqueta
        if u == v:
            x, y = pos[u]
            ax.text(x, y + 0.30, label, ha='center', va='center',
                    fontsize=8, color=PALETTE['accent3'],
                    bbox=dict(boxstyle='round,pad=0.2',
                              fc=PALETTE['bg'], ec='none', alpha=0.85))
        else:
            mx = (pos[u][0] + pos[v][0]) / 2
            my = (pos[u][1] + pos[v][1]) / 2
            if rad != 0.0:
                dx = pos[v][1] - pos[u][1]
                dy = pos[u][0] - pos[v][0]
                norm = (dx**2 + dy**2)**0.5 or 1
                mx += rad * 0.4 * dx / norm
                my += rad * 0.4 * dy / norm
            ax.text(mx, my, label, ha='center', va='center',
                    fontsize=8, color=PALETTE['accent3'],
                    bbox=dict(boxstyle='round,pad=0.2',
                              fc=PALETTE['bg'], ec='none', alpha=0.85))

    # Flecha de entrada al estado inicial
    ix, iy = pos[initial]
    ax.annotate('', xy=(ix, iy), xytext=(ix - 0.35, iy),
                arrowprops=dict(arrowstyle='->', color=PALETTE['accent1'], lw=2.0))
    ax.text(ix - 0.42, iy, 'start', ha='right', va='center',
            fontsize=8, color=PALETTE['accent1'])

    # Leyenda
    patches = [
        mpatches.Patch(color=PALETTE['node_init'], label='Estado inicial'),
        mpatches.Patch(color=PALETTE['node_fin'],  label='Estado final'),
        mpatches.Patch(color=PALETTE['node_both'], label='Inicial + final'),
        mpatches.Patch(color=PALETTE['accent2'],   label='λ-transición'),
    ]
    ax.legend(handles=patches, loc='lower right', fontsize=7,
              facecolor=PALETTE['bg'], edgecolor=PALETTE['edge'],
              labelcolor=PALETTE['label'])


def plot_automata(dfa: DFA, nfda: NFDALambda, filename='dfa_to_nfda.png'):
    fig, axes = plt.subplots(1, 2, figsize=(18, 8))
    fig.patch.set_facecolor(PALETTE['bg'])

    # ── DFA original (transiciones como conjuntos para el drawer) ──
    dfa_trans_sets = {
        q: {sym: {dest} for sym, dest in trans.items()}
        for q, trans in dfa.transitions.items()
    }
    _draw_automaton(axes[0],
                    states=dfa.states, alphabet=dfa.alphabet,
                    transitions=dfa_trans_sets,
                    initial=dfa.initial, finals=dfa.finals,
                    title='DFA  (autómata original)')

    # ── NFDA-λ resultante ──
    _draw_automaton(axes[1],
                    states=nfda.states, alphabet=nfda.alphabet,
                    transitions=nfda.transitions,
                    initial=nfda.initial, finals=nfda.finals,
                    title='NFDA-λ equivalente  (con λ-transiciones)',
                    lambda_sym=NFDALambda.LAMBDA)

    fig.suptitle('Conversión DFA → NFDA-λ',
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
    """DFA: acepta cadenas sobre {a,b} que terminan en 'ab'."""
    print("\n" + "█"*60)
    print("  EJEMPLO 1 — DFA: cadenas que terminan en 'ab'")
    print("█"*60)
    states = {'q0', 'q1', 'q2'}
    alpha  = {'a', 'b'}
    trans  = {
        'q0': {'a': 'q1', 'b': 'q0'},
        'q1': {'a': 'q1', 'b': 'q2'},
        'q2': {'a': 'q1', 'b': 'q0'},
    }
    return DFA(states, alpha, trans, 'q0', {'q2'})


def ejemplo_2():
    """DFA: acepta cadenas sobre {0,1} con número par de 0's."""
    print("\n" + "█"*60)
    print("  EJEMPLO 2 — DFA: número par de 0's")
    print("█"*60)
    states = {'p', 'q'}
    alpha  = {'0', '1'}
    trans  = {
        'p': {'0': 'q', '1': 'p'},
        'q': {'0': 'p', '1': 'q'},
    }
    return DFA(states, alpha, trans, 'p', {'p'})


def ejemplo_3():
    """DFA: acepta cadenas sobre {a,b} que contienen 'aba'."""
    print("\n" + "█"*60)
    print("  EJEMPLO 3 — DFA: cadenas que contienen la subcadena 'aba'")
    print("█"*60)
    states = {'s0', 's1', 's2', 's3'}
    alpha  = {'a', 'b'}
    trans  = {
        's0': {'a': 's1', 'b': 's0'},
        's1': {'a': 's1', 'b': 's2'},
        's2': {'a': 's3', 'b': 's0'},
        's3': {'a': 's3', 'b': 's3'},
    }
    return DFA(states, alpha, trans, 's0', {'s3'})


# ══════════════════════════════════════════════════════
#  MODO INTERACTIVO
# ══════════════════════════════════════════════════════

def ingresar_dfa_manual():
    print("\n" + "═"*60)
    print("  INGRESO MANUAL DE DFA")
    print("═"*60)
    states_in = input("  Estados (separados por coma, ej: q0,q1,q2): ").split(',')
    states    = {s.strip() for s in states_in}
    alpha_in  = input("  Alfabeto (ej: a,b): ").split(',')
    alphabet  = {s.strip() for s in alpha_in}
    initial   = input("  Estado inicial: ").strip()
    finals_in = input("  Estados finales (ej: q2,q3): ").split(',')
    finals    = {s.strip() for s in finals_in}

    print(f"  Ingresa transiciones. Símbolo '∅' o enter = sin transición.")
    trans = {q: {} for q in states}
    for q in sorted(states):
        for s in sorted(alphabet):
            raw = input(f"    δ({q}, {s}) = ").strip()
            if raw and raw != '∅':
                trans[q][s] = raw
    return DFA(states, alphabet, trans, initial, finals)


# ══════════════════════════════════════════════════════
#  FUNCIÓN PRINCIPAL DE EJECUCIÓN
# ══════════════════════════════════════════════════════

def run(dfa: DFA, img_name: str):
    # 1. Tupla DFA
    dfa.print_tuple()

    # 2. Conversión
    print("═"*60)
    print("  CONVIRTIENDO DFA → NFDA-λ …")
    print("  Estrategia: nuevo q_init con λ → q₀_DFA,")
    print("              nuevo q_final con λ desde cada estado final.")
    print("═"*60)
    nfda = dfa_to_nfda_lambda(dfa)
    print(f"  Estados NFDA-λ generados : {len(nfda.states)}")
    print(f"  Estados finales NFDA-λ   : {len(nfda.finals)}")
    print()

    # 3. Tupla NFDA-λ
    nfda.print_tuple()

    # 4. Cierres-λ
    nfda.print_closures()

    # 5. Lenguaje
    nfda.describe_language(max_len=6)

    # 6. Verificación cruzada (muestra primeras 6 cadenas aceptadas por DFA)
    print("═"*60)
    print("  VERIFICACIÓN CRUZADA (primeras cadenas aceptadas por DFA)")
    print("═"*60)
    syms  = sorted(dfa.alphabet)
    queue = deque([''])
    vis   = {''}
    count = 0
    while queue and count < 8:
        w = queue.popleft()
        if dfa.accepts(w):
            nfda_ok = nfda.accepts(w)
            label   = '"ε"' if not w else f'"{w}"'
            mark    = "✓" if nfda_ok else "✗ DISCREPANCIA"
            print(f"  DFA acepta {label:>10}  →  NFDA-λ: {mark}")
            count += 1
        if len(w) < 6:
            for s in syms:
                nw = w + s
                if nw not in vis:
                    vis.add(nw)
                    queue.append(nw)
    print()

    # 7. Gráfico
    plot_automata(dfa, nfda, img_name)
    return nfda


# ══════════════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════════════

def main():
    print()
    print("╔══════════════════════════════════════════════════════╗")
    print("║   CONVERTIDOR  DFA  →  NFDA-λ                        ║")
    print("║   Teoría de Autómatas y Lenguajes Formales            ║")
    print("╚══════════════════════════════════════════════════════╝")
    print()
    print("  Selecciona una opción:")
    print("  [1] Ejemplo 1 — cadenas que terminan en 'ab'")
    print("  [2] Ejemplo 2 — número par de 0's")
    print("  [3] Ejemplo 3 — cadenas que contienen 'aba'")
    print("  [4] Ingresar DFA manualmente")
    print()
    op = input("  Opción [1-4, default=1]: ").strip() or '1'

    dfa_map = {'1': ejemplo_1, '2': ejemplo_2, '3': ejemplo_3}
    img_map = {
        '1': 'dfa_nfda_ej1.png',
        '2': 'dfa_nfda_ej2.png',
        '3': 'dfa_nfda_ej3.png',
        '4': 'dfa_nfda_manual.png',
    }

    if op in dfa_map:
        dfa = dfa_map[op]()
    elif op == '4':
        dfa = ingresar_dfa_manual()
    else:
        print("  Opción inválida, usando ejemplo 1.")
        dfa = ejemplo_1()
        op  = '1'

    img  = img_map.get(op, 'dfa_nfda.png')
    nfda = run(dfa, img)

    # Prueba interactiva de cadenas
    print("═"*60)
    print("  PRUEBA DE CADENAS  (escribe 'salir' para terminar)")
    print("═"*60)
    while True:
        w = input("  Cadena (enter = ε): ").strip()
        if w.lower() in ('salir', 'exit', 'q'):
            break
        dfa_ok  = dfa.accepts(w)
        nfda_ok = nfda.accepts(w)
        label   = f'"{w}"' if w else '"ε"'
        print(f"  DFA  : {'✓ ACEPTADA' if dfa_ok  else '✗ RECHAZADA'}")
        print(f"  NFDA-λ: {'✓ ACEPTADA' if nfda_ok else '✗ RECHAZADA'}")
        if dfa_ok != nfda_ok:
            print("  ⚠  DISCREPANCIA — revisar construcción")
        print()

    print("\n  ¡Fin del programa! Grafo guardado como PNG.\n")


if __name__ == '__main__':
    main()
