"""
=============================================================
  COMPARACIÓN MÁQUINA MEALY  vs  MÁQUINA MOORE
=============================================================
  Reconocedor de paridad (par/impar de 1s en una cadena binaria)

  MEALY: salida ligada a la TRANSICIÓN  δ(q,a) → (q', salida)
  MOORE: salida ligada al ESTADO        λ(q)   → salida

  Alfabeto: {0, 1}
  Salida:   "PAR" cuando se ha leído un número par de 1s
            "IMPAR" en caso contrario

  ─ Máquina MEALY ────────────────────────────────────────────
      Estado q0: hemos leído par cantidad de 1s
      Estado q1: hemos leído impar cantidad de 1s

      δ / salida_en_transición:
          (q0, 0) → q0 / PAR
          (q0, 1) → q1 / IMPAR
          (q1, 0) → q1 / IMPAR
          (q1, 1) → q0 / PAR

  ─ Máquina MOORE ────────────────────────────────────────────
      Mismos estados, pero la salida se lee AL ENTRAR al estado.
      λ(q0) = PAR    λ(q1) = IMPAR

      δ (mismo):
          (q0, 0) → q0    (q0, 1) → q1
          (q1, 0) → q1    (q1, 1) → q0
=============================================================
"""

import time


def paso(msg="", delay=1.0):
    if msg:
        print(msg)
    time.sleep(delay)

# ══════════════════════════════════════════════════════════════
#  MÁQUINA MEALY
# ══════════════════════════════════════════════════════════════
MEALY_STATES  = ["q0", "q1"]
MEALY_INITIAL = "q0"
# δ_mealy[(estado, símbolo)] = (siguiente_estado, salida)
MEALY_DELTA = {
    ("q0", "0"): ("q0", "PAR"),
    ("q0", "1"): ("q1", "IMPAR"),
    ("q1", "0"): ("q1", "IMPAR"),
    ("q1", "1"): ("q0", "PAR"),
}

def simular_mealy(cadena):
    print("=" * 55)
    print("  MÁQUINA MEALY  —  Paridad de 1s")
    print("=" * 55)
    paso()

    estado = MEALY_INITIAL
    print(f"  Estado inicial: {estado}  (cuenta de 1s = PAR)\n")
    paso()

    salidas = []
    for i, sym in enumerate(cadena, 1):
        print(f"  Paso {i}: leer símbolo '{sym}'")
        paso(delay=0.5)

        sig, salida = MEALY_DELTA[(estado, sym)]
        print(f"    δ({estado}, '{sym}') → {sig}   |   salida: {salida}")
        estado = sig
        salidas.append(salida)
        paso()

    resultado_final = salidas[-1] if salidas else "PAR"
    print(f"\n  Cadena: {''.join(cadena)}")
    print(f"  Salidas en cada transición: {salidas}")
    print(f"  Resultado final: {resultado_final}")
    print("=" * 55)

# ══════════════════════════════════════════════════════════════
#  MÁQUINA MOORE
# ══════════════════════════════════════════════════════════════
MOORE_STATES  = ["q0", "q1"]
MOORE_INITIAL = "q0"
MOORE_OUTPUT  = {"q0": "PAR", "q1": "IMPAR"}
MOORE_DELTA   = {
    ("q0", "0"): "q0",
    ("q0", "1"): "q1",
    ("q1", "0"): "q1",
    ("q1", "1"): "q0",
}

def simular_moore(cadena):
    print("=" * 55)
    print("  MÁQUINA MOORE  —  Paridad de 1s")
    print("=" * 55)
    paso()

    estado = MOORE_INITIAL
    print(f"  Estado inicial: {estado}  →  salida: {MOORE_OUTPUT[estado]}\n")
    paso()

    for i, sym in enumerate(cadena, 1):
        print(f"  Paso {i}: leer símbolo '{sym}'")
        paso(delay=0.5)

        sig = MOORE_DELTA[(estado, sym)]
        salida = MOORE_OUTPUT[sig]
        print(f"    δ({estado}, '{sym}') → {sig}   |   λ({sig}) = {salida}")
        estado = sig
        paso()

    print(f"\n  Cadena: {''.join(cadena)}")
    print(f"  Estado final: {estado}   →  {MOORE_OUTPUT[estado]}")
    print("=" * 55)

# ══════════════════════════════════════════════════════════════
#  DIBUJAR AMBOS GRAFOS  (figura con 2 subplots)
# ══════════════════════════════════════════════════════════════
from graphviz import Digraph

def dibujar_grafos():

    print("\n[*] Generando grafo MEALY...")

    mealy = Digraph("Mealy")
    mealy.attr(rankdir="LR")

    mealy.node("inicio", shape="point")

    mealy.node("q0")
    mealy.node("q1")

    mealy.edge("inicio", "q0")

    mealy.edge("q0", "q0", label="0 / PAR")
    mealy.edge("q0", "q1", label="1 / IMPAR")
    mealy.edge("q1", "q1", label="0 / IMPAR")
    mealy.edge("q1", "q0", label="1 / PAR")

    mealy.render(
        "Grafo_Mealy",
        format="png",
        view=True,
        cleanup=True
    )

    print("[✓] Grafo Mealy generado.")

    print("\n[*] Generando grafo MOORE...")

    moore = Digraph("Moore")
    moore.attr(rankdir="LR")

    moore.node("inicio", shape="point")

    moore.node("q0", "q0\nPAR")
    moore.node("q1", "q1\nIMPAR")

    moore.edge("inicio", "q0")

    moore.edge("q0", "q0", label="0")
    moore.edge("q0", "q1", label="1")
    moore.edge("q1", "q1", label="0")
    moore.edge("q1", "q0", label="1")

    moore.render(
        "Grafo_Moore",
        format="png",
        view=True,
        cleanup=True
    )

    print("[✓] Grafo Moore generado.")
    
# ─── Main ────────────────────────────────────────────────────
if __name__ == "__main__":
    cadena = list("1101")
    simular_mealy(cadena)
    print()
    simular_moore(cadena)
    dibujar_grafos()