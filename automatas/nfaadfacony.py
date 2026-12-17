# =========================================================
# CONVERSIÓN NFA-λ A DFA
# CON PAUSAS, TABLAS, GRAFOS Y PRUEBAS
# =========================================================

# Librerías necesarias:
# pip install graphviz pandas

from collections import deque
from graphviz import Digraph
import pandas as pd
import time

# =========================================================
# FUNCIÓN PAUSA
# =========================================================

def pausa():
    input("\nPresione ENTER para continuar...\n")


# =========================================================
# DEFINICIÓN DEL NFA-λ
# =========================================================

LAMBDA = "λ"

estados = {"A", "B", "C", "D"}

alfabeto = {"0", "1"}

estado_inicial = "A"

estados_finales = {"D"}

# =========================================================
# TRANSICIONES DEL NFA-λ
# =========================================================

transiciones = {
    ("A", "0"): {"A", "B"},
    ("A", "1"): {"A"},
    ("A", LAMBDA): {"B"},

    ("B", "0"): {"C"},
    ("B", "1"): {"D"},

    ("C", "0"): {"B"},
    ("C", "1"): {"C", "D"},

    ("D", "0"): {"D"},
    ("D", "1"): {"D"}
}


# =========================================================
# MOSTRAR QUÍNTUPLA
# =========================================================

def mostrar_quintupla():

    print("===================================")
    print("QUÍNTUPLA DEL NFA-λ")
    print("===================================\n")

    print("Q  =", estados)
    print("Σ  =", alfabeto)
    print("q0 =", estado_inicial)
    print("F  =", estados_finales)

    print("\nδ =")

    for clave, valor in transiciones.items():
        print(f"δ{clave} = {valor}")
        time.sleep(0.4)

    pausa()


# =========================================================
# MATRIZ DE TRANSICIÓN
# =========================================================

def matriz_transicion():

    print("===================================")
    print("MATRIZ DE TRANSICIÓN DEL NFA-λ")
    print("===================================\n")

    columnas = ["0", "1", LAMBDA]

    datos = []

    for estado in sorted(estados):
        fila = []

        for simbolo in columnas:
            fila.append(str(transiciones.get((estado, simbolo), set())))

        datos.append(fila)

    df = pd.DataFrame(
        datos,
        index=sorted(estados),
        columns=columnas
    )

    print(df)

    pausa()


# =========================================================
# GRAFICAR NFA-λ
# =========================================================

def graficar_nfa_lambda():

    print("Generando grafo NFA-λ...")
    time.sleep(1)

    dot = Digraph("NFA_LAMBDA")
    dot.attr(rankdir="LR")

    dot.node("", shape="none")

    for estado in estados:
        if estado in estados_finales:
            dot.node(estado, shape="doublecircle")
        else:
            dot.node(estado, shape="circle")

    dot.edge("", estado_inicial)

    for (origen, simbolo), destinos in transiciones.items():

        for destino in destinos:

            if simbolo == LAMBDA:
                dot.edge(origen, destino, label=simbolo, style="dashed")
            else:
                dot.edge(origen, destino, label=simbolo)

    dot.render("NFA_LAMBDA", format="png", view=True)

    print("✅ Grafo NFA-λ generado")

    pausa()


# =========================================================
# λ-CLAUSURA
# =========================================================

def lambda_closure(conjunto_estados):

    clausura = set(conjunto_estados)
    pila = list(conjunto_estados)

    while pila:

        estado = pila.pop()

        for destino in transiciones.get((estado, LAMBDA), set()):

            if destino not in clausura:

                clausura.add(destino)
                pila.append(destino)

    return frozenset(clausura)


# =========================================================
# MOVE
# =========================================================

def move(conjunto_estados, simbolo):

    resultado = set()

    for estado in conjunto_estados:

        resultado.update(
            transiciones.get((estado, simbolo), set())
        )

    return resultado


# =========================================================
# CONVERSIÓN NFA-λ → DFA
# =========================================================

def convertir_a_dfa():

    print("===================================")
    print("CONVERSIÓN PASO A PASO NFA-λ → DFA")
    print("===================================\n")

    inicial = lambda_closure({estado_inicial})

    cola = deque([inicial])

    visitados = {inicial}

    transiciones_dfa = {}

    finales_dfa = set()

    paso = 1

    while cola:

        actual = cola.popleft()

        print(f"\n========== PASO {paso} ==========")
        print("Estado actual:", set(actual))

        time.sleep(1)

        if estados_finales.intersection(actual):
            finales_dfa.add(actual)

        for simbolo in sorted(alfabeto):

            print(f"\nProcesando símbolo '{simbolo}'")

            mover = move(actual, simbolo)

            print("MOVE =", mover)

            nuevo_estado = lambda_closure(mover)

            print("λ-CLAUSURA =", set(nuevo_estado))

            transiciones_dfa[(actual, simbolo)] = nuevo_estado

            if nuevo_estado not in visitados:

                visitados.add(nuevo_estado)
                cola.append(nuevo_estado)

                print("✅ Nuevo estado agregado")

            else:

                print("⚠ Estado ya existente")

            time.sleep(1)

        paso += 1

        pausa()

    return visitados, transiciones_dfa, inicial, finales_dfa


# =========================================================
# TABLA FINAL DEL DFA
# =========================================================

def tabla_dfa(estados_dfa, transiciones_dfa):

    print("===================================")
    print("TABLA FINAL DEL DFA")
    print("===================================\n")

    nombres = {}

    letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    for i, estado in enumerate(estados_dfa):
        nombres[estado] = letras[i]

    filas = []
    indices = []

    for estado in estados_dfa:

        fila = []

        for simbolo in sorted(alfabeto):

            destino = transiciones_dfa[(estado, simbolo)]

            fila.append(nombres[destino])

        filas.append(fila)

        indices.append(f"{nombres[estado]} = {set(estado)}")

    df = pd.DataFrame(
        filas,
        index=indices,
        columns=sorted(alfabeto)
    )

    print(df)

    pausa()

    return nombres


# =========================================================
# GRAFICAR DFA
# =========================================================

def graficar_dfa(
        estados_dfa,
        transiciones_dfa,
        inicial,
        finales_dfa,
        nombres):

    print("Generando grafo DFA...")
    time.sleep(1)

    dot = Digraph("DFA_RESULTANTE")
    dot.attr(rankdir="LR")

    dot.node("", shape="none")

    for estado in estados_dfa:

        nombre = nombres[estado]

        if estado in finales_dfa:
            dot.node(nombre, label=str(set(estado)), shape="doublecircle")
        else:
            dot.node(nombre, label=str(set(estado)), shape="circle")

    dot.edge("", nombres[inicial])

    for (origen, simbolo), destino in transiciones_dfa.items():

        dot.edge(
            nombres[origen],
            nombres[destino],
            label=simbolo
        )

    dot.render("DFA_RESULTANTE", format="png", view=True)

    print("✅ Grafo DFA generado")

    pausa()


# =========================================================
# PROBAR CADENAS
# =========================================================

def probar_cadena(
        cadena,
        transiciones_dfa,
        inicial,
        finales_dfa):

    estado_actual = inicial

    print(f"\nProbando cadena: '{cadena}'")

    if cadena == "":
        print("Cadena vacía λ")

    for simbolo in cadena:

        if simbolo not in alfabeto:
            print("❌ Símbolo no pertenece al alfabeto")
            pausa()
            return

        estado_actual = transiciones_dfa[(estado_actual, simbolo)]

        print("→", set(estado_actual))

        time.sleep(1)

    if estado_actual in finales_dfa:
        print("✅ CADENA ACEPTADA")
    else:
        print("❌ CADENA RECHAZADA")

    pausa()


# =========================================================
# CONCLUSIÓN
# =========================================================

def conclusion():

    print("===================================")
    print("CONCLUSIÓN")
    print("===================================\n")

    texto = (
        "El programa permitió representar un NFA-λ, "
        "mostrar su quíntupla y matriz de transición, "
        "calcular la clausura lambda, realizar la conversión "
        "paso a paso hacia un DFA mediante construcción de "
        "subconjuntos, generar la tabla final, graficar los "
        "autómatas y probar cadenas para verificar si son "
        "aceptadas o rechazadas."
    )

    for palabra in texto.split():
        print(palabra, end=" ", flush=True)
        time.sleep(0.1)

    print("\n")


# =========================================================
# PROGRAMA PRINCIPAL
# =========================================================

print("===================================")
print("NFA-λ A DFA")
print("===================================\n")

mostrar_quintupla()

matriz_transicion()

graficar_nfa_lambda()

(
    estados_dfa,
    transiciones_dfa,
    inicial,
    finales_dfa
) = convertir_a_dfa()

nombres = tabla_dfa(
    estados_dfa,
    transiciones_dfa
)

graficar_dfa(
    estados_dfa,
    transiciones_dfa,
    inicial,
    finales_dfa,
    nombres
)

# =========================================================
# PRUEBAS
# =========================================================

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
    "101010"
]

for cadena in pruebas:

    probar_cadena(
        cadena,
        transiciones_dfa,
        inicial,
        finales_dfa
    )

conclusion()

print("✅ Programa finalizado")