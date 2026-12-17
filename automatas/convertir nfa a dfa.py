"""
Conversión de NDFA a DFA - Ejemplo 4.4
NDFA: A = <I, S, S0, delta, F>

I  = {a, b}
S  = {r, s, t}
S0 = {r, s}
F  = {t}
"""

import sys
import io
from collections import deque

# =========================================================
# FIX UTF-8 PARA WINDOWS
# =========================================================

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':

    sys.stdout = io.TextIOWrapper(
        sys.stdout.buffer,
        encoding='utf-8',
        errors='replace'
    )

# =========================================================
# FUNCIÓN PAUSA
# =========================================================

def pausa():

    input("\nPresione ENTER para continuar...\n")

# =========================================================
# DEFINICIÓN DEL NDFA
# =========================================================

ALPHABET = {'a', 'b'}

NDFA_DELTA = {

    ('r', 'a'): frozenset({'s'}),
    ('r', 'b'): frozenset(),

    ('s', 'a'): frozenset(),
    ('s', 'b'): frozenset({'r', 't'}),

    ('t', 'a'): frozenset(),
    ('t', 'b'): frozenset({'t'}),
}

NDFA_START_STATES = frozenset({'r', 's'})

NDFA_FINAL_STATES = frozenset({'t'})

# =========================================================
# FUNCIÓN DE TRANSICIÓN EXTENDIDA
# =========================================================

def delta_hat_single(state: str, string: str) -> frozenset:

    current = frozenset({state})

    for symbol in string:

        next_states = frozenset()

        for q in current:

            next_states = next_states | NDFA_DELTA.get(
                (q, symbol),
                frozenset()
            )

        current = next_states

    return current

# =========================================================
# TRANSICIÓN PARA CONJUNTOS
# =========================================================

def delta_hat_set(states: frozenset, string: str) -> frozenset:

    result = frozenset()

    for s in states:

        result = result | delta_hat_single(s, string)

    return result

# =========================================================
# CONVERSIÓN NDFA → DFA
# =========================================================

def ndfa_to_dfa():

    dfa_start = NDFA_START_STATES

    dfa_delta = {}

    dfa_states = set()

    dfa_final = set()

    queue = deque([dfa_start])

    visited = {dfa_start}

    while queue:

        current_set = queue.popleft()

        dfa_states.add(current_set)

        # Estado final

        if current_set & NDFA_FINAL_STATES:

            dfa_final.add(current_set)

        for symbol in sorted(ALPHABET):

            next_set = frozenset().union(

                *(NDFA_DELTA.get((s, symbol), frozenset())
                  for s in current_set)

            )

            dfa_delta[(current_set, symbol)] = next_set

            if next_set not in visited:

                visited.add(next_set)

                queue.append(next_set)

    return dfa_start, dfa_states, dfa_delta, dfa_final

# =========================================================
# FORMATO DE IMPRESIÓN
# =========================================================

def fmt(state_set: frozenset) -> str:

    if not state_set:

        return "{}"

    return "{" + ", ".join(sorted(state_set)) + "}"

# =========================================================
# MOSTRAR NDFA
# =========================================================

def print_ndfa():

    print("=" * 55)
    print("NDFA (Automata Finito No Determinista)")
    print("=" * 55)

    print(f"Alfabeto I    : {sorted(ALPHABET)}")
    print("Estados S     : r, s, t")
    print(f"Estado inicial: {fmt(NDFA_START_STATES)}")
    print(f"Estados final : {fmt(NDFA_FINAL_STATES)}")

    print()
    print("Tabla de transiciones delta:\n")

    print(f"{'Estado':<10} {'a':<15} {'b'}")

    print("-" * 40)

    for state in ['r', 's', 't']:

        a_val = fmt(
            NDFA_DELTA.get((state, 'a'), frozenset())
        )

        b_val = fmt(
            NDFA_DELTA.get((state, 'b'), frozenset())
        )

        print(f"{state:<10} {a_val:<15} {b_val}")

    pausa()

# =========================================================
# MOSTRAR DFA
# =========================================================

def print_dfa(dfa_start, dfa_states, dfa_delta, dfa_final):

    print()
    print("=" * 55)
    print("DFA RESULTANTE")
    print("=" * 55)

    state_list = sorted(
        dfa_states,
        key=lambda s: (len(s), sorted(s))
    )

    print(f"Estado inicial: {fmt(dfa_start)}")

    print(
        "Estados finales:",
        ", ".join(
            fmt(s)
            for s in sorted(
                dfa_final,
                key=lambda x: sorted(x)
            )
        )
    )

    print()
    print("Tabla de transiciones:\n")

    print(f"{'Estado':<22} {'a':<22} {'b'}")

    print("-" * 60)

    for state in state_list:

        marker = "->" if state == dfa_start else "  "

        final = "*" if state in dfa_final else " "

        label = f"{marker}{final} {fmt(state)}"

        a_val = fmt(
            dfa_delta.get((state, 'a'), frozenset())
        )

        b_val = fmt(
            dfa_delta.get((state, 'b'), frozenset())
        )

        print(f"{label:<22} {a_val:<22} {b_val}")

    pausa()

# =========================================================
# SIMULACIÓN DEL DFA
# =========================================================

def simulate_dfa(
        dfa_start,
        dfa_delta,
        dfa_final,
        string: str
):

    current = dfa_start

    print(f"\nProcesando cadena: '{string}'\n")

    for symbol in string:

        print(
            f"{fmt(current)} --{symbol}--> ",
            end=""
        )

        current = dfa_delta.get(
            (current, symbol),
            frozenset()
        )

        print(fmt(current))

    print()

    if current in dfa_final:

        print("CADENA ACEPTADA")

    else:

        print("CADENA RECHAZADA")

# =========================================================
# PRUEBAS
# =========================================================

def run_tests(dfa_start, dfa_delta, dfa_final):

    print()
    print("=" * 55)
    print("PRUEBAS DEL DFA")
    print("=" * 55)

    test_strings = [

        "b",
        "ab",
        "abb",
        "abab",
        "ababb",
        "ababbb",
        "a",
        "aa",
        "ba",
        "",
        "bb",
        "ababab"
    ]

    for string in test_strings:

        simulate_dfa(
            dfa_start,
            dfa_delta,
            dfa_final,
            string
        )

        pausa()

# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    print_ndfa()

    print()
    print("Funcion de transicion extendida delta_hat:\n")

    examples = [

        ("r", "ab"),
        ("s", "b"),
        ("r", "abb"),
        ("s", "ba")
    ]

    for state, word in examples:

        result = delta_hat_single(state, word)

        print(
            f"delta_hat({state}, '{word}') = {fmt(result)}"
        )

    pausa()

    print()
    print("Convirtiendo NDFA → DFA...\n")

    dfa_start, dfa_states, dfa_delta, dfa_final = ndfa_to_dfa()

    pausa()

    print_dfa(
        dfa_start,
        dfa_states,
        dfa_delta,
        dfa_final
    )

    run_tests(
        dfa_start,
        dfa_delta,
        dfa_final
    )

    print()
    print("=" * 55)
    print(f"Total de estados en el DFA: {len(dfa_states)}")
    print("=" * 55)

    pausa()