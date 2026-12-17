# ======================================
# DFA + GRAFO (VENDING MACHINE)
# ======================================

from graphviz import Digraph

# ======================
# DEFINICIÓN DEL DFA
# ======================

states = ["Idle", "Processing", "Sold", "Sold Out"]
alphabet = ["00", "01", "10", "11"]
initial_state = "Idle"
accept_states = ["Sold"]

# DFA COMPLETO (TODAS LAS TRANSICIONES)
delta = {
    ("Idle", "00"): "Idle",
    ("Idle", "01"): "Processing",
    ("Idle", "10"): "Idle",
    ("Idle", "11"): "Idle",

    ("Processing", "00"): "Processing",
    ("Processing", "01"): "Processing",
    ("Processing", "10"): "Sold",
    ("Processing", "11"): "Sold Out",

    ("Sold", "00"): "Sold",
    ("Sold", "01"): "Sold",
    ("Sold", "10"): "Sold",
    ("Sold", "11"): "Sold Out",

    ("Sold Out", "00"): "Idle",
    ("Sold Out", "01"): "Sold Out",
    ("Sold Out", "10"): "Sold Out",
    ("Sold Out", "11"): "Sold Out",
}

# ======================
# GENERAR GRAFO
# ======================

dot = Digraph()

# Estados
for state in states:
    if state in accept_states:
        dot.node(state, shape="doublecircle")
    else:
        dot.node(state)

# Flecha inicial
dot.node("", shape="none")
dot.edge("", initial_state)

# Transiciones AGRUPADAS (como la imagen)
dot.edge("Idle", "Idle", label="00,10,11")
dot.edge("Idle", "Processing", label="01")

dot.edge("Processing", "Processing", label="00,01")
dot.edge("Processing", "Sold", label="10")
dot.edge("Processing", "Sold Out", label="11")

dot.edge("Sold", "Sold", label="00,01,10")
dot.edge("Sold", "Sold Out", label="11")

dot.edge("Sold Out", "Sold Out", label="01,10,11")
dot.edge("Sold Out", "Idle", label="00")

# Exportar imagen
dot.render("grafo_vending_machine", format="png", view=True)

# ======================
# SIMULADOR
# ======================

def dfa_simulator(input_string):
    estado = initial_state
    simbolos = input_string.strip().split()

    print("\nEstado inicial:", estado)

    for simbolo in simbolos:
        if simbolo not in alphabet:
            print("Error: símbolo inválido ->", simbolo)
            return

        estado = delta[(estado, simbolo)]
        print("Entrada:", simbolo, "-> Estado:", estado)

    if estado in accept_states:
        print("Resultado: ACEPTADA")
    else:
        print("Resultado: RECHAZADA")


# PRUEBA
dfa_simulator("01 10")
dfa_simulator("01 11")