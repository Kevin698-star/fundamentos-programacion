"""
=============================================================
  CONTROL DE TRÁFICO SUSTENTADO  —  MÁQUINA DE ESTADOS FINITOS
=============================================================
  Semáforo de intersección con sensor de tráfico.

  ENTRADAS (por cada ciclo):
      sensor = 1  →  hay vehículos esperando en la vía secundaria
      sensor = 0  →  vía secundaria libre

  ESTADOS:
      VV  (verde principal  / rojo secundaria)   salida: "VÍA PRINCIPAL ABIERTA"
      AV  (amarillo principal / rojo secundaria) salida: "PRECAUCIÓN — cambiando"
      RV  (rojo principal / verde secundaria)    salida: "VÍA SECUNDARIA ABIERTA"
      RA  (rojo principal / amarillo secundaria) salida: "PRECAUCIÓN — cambiando"

  TRANSICIONES:
      VV  →(sensor=0)→ VV   (sigue verde si no hay tráfico secundario)
      VV  →(sensor=1)→ AV   (inicia cambio si hay demanda)
      AV  →(*)→       RV    (siempre pasa a rojo principal)
      RV  →(sensor=1)→ RV   (sigue verde secundaria si aún hay vehículos)
      RV  →(sensor=0)→ RA   (inicia retorno)
      RA  →(*)→       VV    (siempre regresa a verde principal)

  Implementado como MÁQUINA DE MOORE
  (la salida depende únicamente del estado activo)
=============================================================
"""

import time
from graphviz import Source

# ─── Pausa ──────────────────────────────────────────────────
def paso(msg="", delay=1.1):
    if msg:
        print(msg)
    time.sleep(delay)

# ─── Definición de la FSM ───────────────────────────────────
STATES   = ["VV", "AV", "RV", "RA"]
INITIAL  = "VV"
INPUTS   = ["0", "1"]           # 0=sin sensor, 1=sensor activo

OUTPUT = {
    "VV": ("VERDE",    "ROJO",    "VÍA PRINCIPAL abierta"),
    "AV": ("AMARILLO", "ROJO",    "PRECAUCIÓN — preparando cambio"),
    "RV": ("ROJO",     "VERDE",   "VÍA SECUNDARIA abierta"),
    "RA": ("ROJO",     "AMARILLO","PRECAUCIÓN — preparando retorno"),
}

# δ(estado, sensor) → siguiente estado
DELTA = {
    ("VV", "0"): "VV",
    ("VV", "1"): "AV",
    ("AV", "0"): "RV",   # amarillo siempre avanza
    ("AV", "1"): "RV",
    ("RV", "0"): "RA",
    ("RV", "1"): "RV",
    ("RA", "0"): "VV",   # amarillo retorno siempre vuelve
    ("RA", "1"): "VV",
}

# ─── Simulación por pasos ────────────────────────────────────
def simular(secuencia_sensores):
    """
    secuencia_sensores: lista de '0' o '1', uno por ciclo de reloj.
    """
    print("=" * 62)
    print("  CONTROL DE TRÁFICO SUSTENTADO  —  Máquina de Moore")
    print("=" * 62)
    paso()

    estado = INITIAL
    ppal, sec, desc = OUTPUT[estado]
    print(f"  Estado inicial : {estado}")
    print(f"  Semáforo       : Principal={ppal}  |  Secundaria={sec}")
    print(f"  Mensaje        : {desc}\n")
    paso()

    for ciclo, sensor in enumerate(secuencia_sensores, 1):
        print(f"  ── Ciclo {ciclo:02d}  |  Sensor = {sensor} "
              f"({'vehículos en secundaria' if sensor == '1' else 'secundaria libre'}) ──")
        paso(delay=0.6)

        siguiente = DELTA.get((estado, sensor), estado)
        print(f"    δ({estado}, {sensor}) → {siguiente}")
        paso(delay=0.5)

        estado = siguiente
        ppal, sec, desc = OUTPUT[estado]
        icono_ppal = {"VERDE": "🟢", "AMARILLO": "🟡", "ROJO": "🔴"}.get(ppal, ppal)
        icono_sec  = {"VERDE": "🟢", "AMARILLO": "🟡", "ROJO": "🔴"}.get(sec, sec)
        print(f"    Principal {icono_ppal}  |  Secundaria {icono_sec}")
        print(f"    ➤ {desc}")
        paso()

    print("\n" + "=" * 62)
    print(f"  Fin de secuencia. Estado final: {estado}")
    print("=" * 62)

def dibujar_grafo():
    print("\n[*] Generando grafo con Graphviz...")

    dot = r'''
    digraph SemaforoMoore {
    layout=neato;
    overlap=false;
    splines=true;

    node [shape=circle];

    S0 [label="S0/\n<G,R,G,R>", pos="2,8!"];
    S1 [label="S1/\n<Y,R,Y,R>", pos="5,8!"];
    S2 [label="S2/\n<R,R,R,G>", pos="8,8!"];

    S3 [label="S3/\n<G,R,Y,R>", pos="2,5!"];
    S4 [label="S4/\n<R,R,R,Y>", pos="5,5!"];

    S5 [label="S5/\n<G,Y,R,R>", pos="2,2!"];
    S6 [label="S6/\n<G,G,R,R>", pos="5,2!"];
    S7 [label="S7/\n<Y,Y,R,R>", pos="8,2!"];

    inicio [shape=point, pos="0.5,8!"];
    inicio -> S0;

    S0 -> S0 [label="<0,0>"];
    S2 -> S2 [label="<0,1>,<1,1>"];
    S6 -> S6 [label="<1,0>,<1,1>"];

    S0 -> S1 [label="<0,1>,<1,1>"];
    S1 -> S2 [label="Σ"];

    S0 -> S3 [label="<1,0>"];
    S3 -> S6 [label="Σ"];

    S2 -> S4 [label="<0,0>,<1,0>"];
    S4 -> S6 [label="<1,0>,<1,1>"];

    S4 -> S0 [label="<0,0>,<0,1>"];

    S6 -> S7 [label="<0,1>"];
    S7 -> S2 [label="Σ"];

    S6 -> S5 [label="<0,0>"];
    S5 -> S0 [label="Σ"];
    }
    '''

    grafo = Source(dot)
    grafo.render("grafo_trafico", format="png", view=True)
    print("[✓] Grafo generado: grafo_trafico.png")

# ─── Main ────────────────────────────────────────────────────
if __name__ == "__main__":
    # Secuencia de sensores para una simulación completa de varios ciclos
    secuencia = ["0", "0", "1", "0", "0", "1", "0", "0"]
    #            sin dem  sin  DEM  sigue  sigue  sin dem  retorno
    simular(secuencia)
    dibujar_grafo()