# =====================================
# GENERADOR DEL LENGUAJE (FINAL)
# =====================================

import itertools

alphabet = ["00", "01", "10", "11"]
initial_state = "Idle"
accept_states = {"Sold"}

# DFA COMPLETO (CORREGIDO)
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


def acepta(cadena):
    estado = initial_state

    for simbolo in cadena:
        estado = delta[(estado, simbolo)]

    return estado in accept_states


def generar_lenguaje(max_longitud=3):
    lenguaje = []

    for longitud in range(1, max_longitud + 1):
        for combinacion in itertools.product(alphabet, repeat=longitud):

            if acepta(combinacion):
                lenguaje.append(" ".join(combinacion))

    return lenguaje


# PRUEBA
lenguaje = generar_lenguaje(3)

print("\nLenguaje generado:\n")
for cadena in lenguaje:
    print(cadena)