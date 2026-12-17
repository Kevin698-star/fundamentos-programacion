# ============================================
# PROYECTO: DFA
# Autor: Rositha
# ============================================

import pandas as pd
import time
from graphviz import Digraph

# =========================================================
# DEFINICIÓN DEL DFA
# =========================================================

estados = {
    "{A}",
    "{A,B}",
    "{A,B,C}",
    "{A,D}",
    "{A,C,D}",
    "{A,B,D}",
    "{A,B,C,D}",
}

alfabeto = {"0", "1"}

estado_inicial = "{A}"

estados_finales = {
    "{A,D}",
    "{A,C,D}",
    "{A,B,D}",
    "{A,B,C,D}",
}

transiciones = {
    ("{A}", "0"): "{A,B}",
    ("{A}", "1"): "{A}",

    ("{A,B}", "0"): "{A,B,C}",
    ("{A,B}", "1"): "{A,D}",

    ("{A,B,C}", "0"): "{A,B,C}",
    ("{A,B,C}", "1"): "{A,C,D}",

    ("{A,D}", "0"): "{A,B,D}",
    ("{A,D}", "1"): "{A,D}",

    ("{A,C,D}", "0"): "{A,B,D}",
    ("{A,C,D}", "1"): "{A,C,D}",

    ("{A,B,D}", "0"): "{A,B,C,D}",
    ("{A,B,D}", "1"): "{A,D}",

    ("{A,B,C,D}", "0"): "{A,B,C,D}",
    ("{A,B,C,D}", "1"): "{A,C,D}",
}

# =========================================================
# FUNCIÓN PAUSA
# =========================================================

def pausa():
    input("\nPresione ENTER para continuar...\n")


# =========================================================
# MOSTRAR QUÍNTUPLA
# =========================================================

def mostrar_quintupla():

    print("===================================")
    print("QUÍNTUPLA DEL DFA")
    print("===================================\n")

    time.sleep(1)

    print("Q  =", estados)
    print("Σ  =", alfabeto)
    print("q0 =", estado_inicial)
    print("F  =", estados_finales)

    print("\nδ =")

    for clave, valor in transiciones.items():
        print(f"δ{clave} = {valor}")
        time.sleep(0.3)

    pausa()


# =========================================================
# MATRIZ DE TRANSICIÓN DEL DFA
# =========================================================

def matriz_transicion_dfa():

    print("===================================")
    print("MATRIZ DE TRANSICIÓN DFA")
    print("===================================\n")

    data = []

    for estado in sorted(estados):
        fila = []

        for simbolo in sorted(alfabeto):
            fila.append(transiciones.get((estado, simbolo), "-"))

        data.append(fila)

    df = pd.DataFrame(
        data,
        index=sorted(estados),
        columns=sorted(alfabeto)
    )

    print(df)

    pausa()


# =========================================================
# GRAFICAR DFA
# =========================================================

def graficar_dfa():

    print("Generando grafo del DFA...")
    time.sleep(1)

    dot = Digraph("DFA")
    dot.attr(rankdir="LR")

    dot.node("inicio", shape="none")

    for estado in estados:
        if estado in estados_finales:
            dot.node(estado, shape="doublecircle")
        else:
            dot.node(estado, shape="circle")

    dot.edge("inicio", estado_inicial)

    for (origen, simbolo), destino in transiciones.items():
        dot.edge(origen, destino, label=simbolo)

    dot.render("DFA", view=True, format="png")

    print("✅ Grafo del DFA generado.\n")

    pausa()


# =========================================================
# PROBAR CADENAS
# =========================================================

def probar_cadena(cadena):

    estado_actual = estado_inicial

    print(f"\nProbando cadena: '{cadena}'")

    time.sleep(1)

    if cadena == "":
        print("Cadena vacía λ")

    for simbolo in cadena:

        print(f"Leyendo símbolo: {simbolo}")

        if simbolo not in alfabeto:
            print("❌ Símbolo no pertenece al alfabeto")
            pausa()
            return

        estado_actual = transiciones[(estado_actual, simbolo)]

        print("Estado actual ->", estado_actual)

        time.sleep(1)

    if estado_actual in estados_finales:
        print("✅ CADENA ACEPTADA")
    else:
        print("❌ CADENA RECHAZADA")

    pausa()


# =========================================================
# CONCLUSIÓN
# =========================================================

def conclusion():

    print("\n===================================")
    print("CONCLUSIÓN")
    print("===================================\n")

    texto = (
        "El programa permitió representar un DFA generado "
        "a partir de un NFA mediante construcción de subconjuntos. "
        "Se mostró su quíntupla, su matriz de transición, "
        "su grafo y se realizaron pruebas con diferentes cadenas "
        "para verificar si son aceptadas o rechazadas."
    )

    for palabra in texto.split():
        print(palabra, end=" ", flush=True)
        time.sleep(0.1)

    print("\n")


# =========================================================
# PROGRAMA PRINCIPAL
# =========================================================

print("\n===================================")
print("AUTÓMATA DFA")
print("===================================\n")

time.sleep(1)

mostrar_quintupla()

matriz_transicion_dfa()

graficar_dfa()

print("===================================")
print("PRUEBAS DEL DFA")
print("===================================")

pruebas = [
    "",
    "0",
    "1",
    "01",
    "10",
    "101",
    "1110",
    "0001",
    "101010",
]

for cadena in pruebas:
    probar_cadena(cadena)

conclusion()

print("✅ Programa finalizado.")