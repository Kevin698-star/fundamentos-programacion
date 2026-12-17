import itertools
import random
from collections import defaultdict
from typing import List, Tuple, Dict

# ---------------------------------------------------------
#  Parámetros del problema (pequeño para que sea manejable)
# ---------------------------------------------------------

# Número de estaciones, hospitales y zonas
L = 2  # estaciones de ambulancias
H = 2  # hospitales con UCI
Z = 2  # zonas de cobertura

# Tráfico: 0=bajo, 1=medio, 2=alto
TRAFFIC_LEVELS = [0, 1, 2]

# Capacidad máxima por recurso (por estación/hospital/zona)
MAX_AMB_PER_STATION = 2
MAX_BEDS_PER_HOSPITAL = 2
MAX_EMERG_PER_ZONE = 2

# Descuento de horizonte infinito
GAMMA = 0.95

# Probabilidades de cambio en emergencias por zona (demanda)
P_UP = 0.3
P_SAME = 0.4
P_DOWN = 0.3

# Probabilidades de cambio en tráfico
P_TRAFFIC_UP = 0.2
P_TRAFFIC_SAME = 0.6
P_TRAFFIC_DOWN = 0.2

# Beneficios por tipo de atención (muy simplificado)
BENEFIT_LEVELS = {
    "leve": 1,     # <10 min
    "grave": 5,    # <8 min
    "critico": 20, # <5 min
}
# Probabilidades de severidad
SEVERITY_PROBS = [
    ("leve", 0.5),
    ("grave", 0.35),
    ("critico", 0.15),
]

# Penalización por paciente no atendido (SLA violado)
PENALTY_UNSERVED = -50

# Costos operativos aproximados
COST_AMB = 50    # por uso de ambulancia
COST_BED = 200   # activar cama UCI
COST_RELOC = 30  # mover ambulancia de estación

# ---------------------------------------------------------
#  Representación de estados y acciones
# ---------------------------------------------------------
# Estado s = (a, b, e, t)
#   a: tuple de longitud L, ambulancias en cada estación
#   b: tuple de longitud H, camas UCI libres en cada hospital
#   e: tuple de longitud Z, emergencias activas en cada zona
#   t: nivel de tráfico (0,1,2)

State = Tuple[Tuple[int, ...], Tuple[int, ...], Tuple[int, ...], int]

# Tipos de acción:
#   "noop"                -> no hacer nada
#   "dispatch"            -> (tipo, est, zona)
#   "relocate"            -> (tipo, origen, destino)
#   "assign"              -> (tipo, zona, hosp)
#   "activate_bed"        -> (tipo, hosp)
Action = Tuple[str, int, int]  # para simplicidad guardamos a lo mucho dos enteros


def clip(x: int, lo: int, hi: int) -> int:
    return max(lo, min(hi, x))


# ---------------------------------------------------------
#  Espacios discretos
# ---------------------------------------------------------

def generate_all_states() -> List[State]:
    """Genera todo S = A x B x E x T (pequeño)"""
    ambulances_space = list(
        itertools.product(range(MAX_AMB_PER_STATION + 1), repeat=L)
    )
    beds_space = list(
        itertools.product(range(MAX_BEDS_PER_HOSPITAL + 1), repeat=H)
    )
    emerg_space = list(
        itertools.product(range(MAX_EMERG_PER_ZONE + 1), repeat=Z)
    )

    states = []
    for a in ambulances_space:
        for b in beds_space:
            for e in emerg_space:
                for t in TRAFFIC_LEVELS:
                    states.append((a, b, e, t))
    return states


def generate_all_actions() -> List[Action]:
    actions = [("noop", -1, -1)]
    # Despacho: escoger estación y zona
    for est in range(L):
        for zona in range(Z):
            actions.append(("dispatch", est, zona))
    # Reubicación: mover una ambulancia de i->j
    for origen in range(L):
        for destino in range(L):
            if origen != destino:
                actions.append(("relocate", origen, destino))
    # Asignación: zona -> hospital
    for zona in range(Z):
        for hosp in range(H):
            actions.append(("assign", zona, hosp))
    # Activar cama adicional
    for hosp in range(H):
        actions.append(("activate_bed", hosp, -1))
    return actions


ALL_STATES = generate_all_states()
ALL_ACTIONS = generate_all_actions()

STATE_INDEX: Dict[State, int] = {s: i for i, s in enumerate(ALL_STATES)}
INDEX_STATE: Dict[int, State] = {i: s for s, i in STATE_INDEX.items()}


# ---------------------------------------------------------
#  Transición estocástica P(s' | s, a)
#  (se genera de forma MUY simplificada y factorizada)
# ---------------------------------------------------------

def demand_transition(e: Tuple[int, ...]) -> List[Tuple[Tuple[int, ...], float]]:
    """Devuelve lista de (nuevo_e, prob) para la demanda."""
    outcomes = []
    # Independencia por zona (aprox): combinamos todas las posibilidades
    per_zone = []
    for ez in e:
        opts = []
        # arriba
        ez_up = clip(ez + 1, 0, MAX_EMERG_PER_ZONE)
        opts.append((ez_up, P_UP))
        # igual
        opts.append((ez, P_SAME))
        # abajo
        ez_down = clip(ez - 1, 0, MAX_EMERG_PER_ZONE)
        opts.append((ez_down, P_DOWN))
        per_zone.append(opts)

    for combo in itertools.product(*per_zone):
        new_e = tuple(c[0] for c in combo)
        prob = 1.0
        for c in combo:
            prob *= c[1]
        outcomes.append((new_e, prob))

    # agrupar probabilidades de estados repetidos
    agg: Dict[Tuple[int, ...], float] = defaultdict(float)
    for st, pr in outcomes:
        agg[st] += pr

    return list(agg.items())


def traffic_transition(t: int) -> List[Tuple[int, float]]:
    res = []
    # subir
    t_up = clip(t + 1, 0, max(TRAFFIC_LEVELS))
    res.append((t_up, P_TRAFFIC_UP))
    # igual
    res.append((t, P_TRAFFIC_SAME))
    # bajar
    t_down = clip(t - 1, 0, max(TRAFFIC_LEVELS))
    res.append((t_down, P_TRAFFIC_DOWN))

    # agrupar
    agg: Dict[int, float] = defaultdict(float)
    for tt, p in res:
        agg[tt] += p
    return list(agg.items())


def control_deterministic(s: State, a: Action) -> State:
    """Parte determinista: actualiza ambulancias y camas según acción."""
    amb, beds, em, t = s
    amb = list(amb)
    beds = list(beds)
    em = list(em)

    kind, i, j = a

    if kind == "noop":
        pass

    elif kind == "dispatch":
        est, zona = i, j
        if 0 <= est < L and 0 <= zona < Z and amb[est] > 0 and em[zona] > 0:
            amb[est] -= 1   # una ambulancia sale
            em[zona] -= 1   # emergencia atendida (por ahora)

    elif kind == "relocate":
        origen, destino = i, j
        if 0 <= origen < L and 0 <= destino < L and origen != destino and amb[origen] > 0:
            amb[origen] -= 1
            amb[destino] = clip(amb[destino] + 1, 0, MAX_AMB_PER_STATION)

    elif kind == "assign":
        zona, hosp = i, j
        if 0 <= zona < Z and 0 <= hosp < H and beds[hosp] > 0 and em[zona] > 0:
            em[zona] -= 1
            beds[hosp] -= 1

    elif kind == "activate_bed":
        hosp = i
        if 0 <= hosp < H:
            beds[hosp] = clip(beds[hosp] + 1, 0, MAX_BEDS_PER_HOSPITAL)

    return (tuple(amb), tuple(beds), tuple(em), t)


def transition(s: State, a: Action) -> List[Tuple[State, float]]:
    """Devuelve lista de (s', prob)."""
    s_control = control_deterministic(s, a)
    amb_c, beds_c, em_c, t_c = s_control

    demand_outcomes = demand_transition(em_c)
    traffic_outcomes = traffic_transition(t_c)

    res = []
    for new_e, p_e in demand_outcomes:
        for new_t, p_t in traffic_outcomes:
            s_next = (amb_c, beds_c, new_e, new_t)
            res.append((s_next, p_e * p_t))

    # agrupar
    agg: Dict[State, float] = defaultdict(float)
    for st, pr in res:
        agg[st] += pr

    return list(agg.items())


# ---------------------------------------------------------
#  Recompensa R(s, a, s')
# ---------------------------------------------------------

def sample_severity() -> str:
    r = random.random()
    acc = 0.0
    for sev, p in SEVERITY_PROBS:
        acc += p
        if r <= acc:
            return sev
    return SEVERITY_PROBS[-1][0]


def reward(s: State, a: Action, s_next: State) -> float:
    amb, beds, em, t = s
    amb2, beds2, em2, t2 = s_next

    kind, i, j = a
    r_total = 0.0

    # Pacientes "servidos" aproximados:
    # si hay reducción en emergencias totales -> interpretamos como pacientes atendidos
    served = max(0, sum(em) - sum(em2))

    for _ in range(served):
        sev = sample_severity()
        r_total += BENEFIT_LEVELS[sev]

    # Pacientes no atendidos (si siguen muchas emergencias)
    unserved = sum(em2)
    r_total += PENALTY_UNSERVED * unserved * 0.1  # factor pequeño para no explotar

    # Costos de recursos según acción
    if kind == "dispatch":
        r_total -= COST_AMB
    elif kind == "relocate":
        r_total -= COST_RELOC
    elif kind == "activate_bed":
        r_total -= COST_BED

    return r_total


# ---------------------------------------------------------
#  Iteración de valor
# ---------------------------------------------------------

def value_iteration(
    theta: float = 1e-2,
    gamma: float = GAMMA,
    max_iter: int = 30,
) -> Tuple[List[float], Dict[int, int]]:
    """
    Devuelve (V, politica) sobre el espacio discreto.

    Se detiene al cumplir el criterio |V_{k+1} - V_k| < theta
    O al llegar a max_iter iteraciones (para evitar tiempos muy largos).
    """
    V = [0.0 for _ in ALL_STATES]
    policy = {i: 0 for i in range(len(ALL_STATES))}  # índice de acción óptima

    for k in range(max_iter):
        delta = 0.0
        for si, s in enumerate(ALL_STATES):
            best_value = float("-inf")
            best_a_index = 0

            for ai, a in enumerate(ALL_ACTIONS):
                total = 0.0
                for s_next, p in transition(s, a):
                    sj = STATE_INDEX[s_next]
                    r_sa = reward(s, a, s_next)
                    total += p * (r_sa + gamma * V[sj])
                if total > best_value:
                    best_value = total
                    best_a_index = ai

            delta = max(delta, abs(best_value - V[si]))
            V[si] = best_value
            policy[si] = best_a_index

        print(f"Iteración de valor k={k+1}, delta={delta:.4f}")
        if delta < theta:
            break

    return V, policy


# ---------------------------------------------------------
#  Simulación de un episodio dado una política (o aleatoria)
# ---------------------------------------------------------

def choose_action(s: State, policy: Dict[int, int] = None) -> Action:
    if policy is None:
        return random.choice(ALL_ACTIONS)
    idx = STATE_INDEX[s]
    a_idx = policy[idx]
    return ALL_ACTIONS[a_idx]


def simulate_episode(
    initial_state: State,
    policy: Dict[int, int] = None,
    steps: int = 20,
) -> None:
    s = initial_state
    total_return = 0.0
    print("Estado inicial:", s)

    for k in range(steps):
        a = choose_action(s, policy)
        outcomes = transition(s, a)
        # muestreamos siguiente estado
        r = random.random()
        acc = 0.0
        s_next = outcomes[0][0]
        for st, p in outcomes:
            acc += p
            if r <= acc:
                s_next = st
                break

        r_step = reward(s, a, s_next)
        total_return += r_step

        print(f"t={k}, estado={s}, accion={a}, recompensa={r_step:.2f}")
        s = s_next

    print("Estado final:", s)
    print("Retorno total aproximado:", total_return)


# ---------------------------------------------------------
#  Ejecución principal
# ---------------------------------------------------------

if __name__ == "__main__":
    print("Número total de estados:", len(ALL_STATES))
    print("Número total de acciones:", len(ALL_ACTIONS))

    # 1) Iteración de valor para obtener política aproximada óptima
    print("Ejecutando iteración de valor...")
    V_opt, policy_opt = value_iteration(theta=5e-2, max_iter=20)
    print("Iteración de valor terminada.")

    # 2) Definir un estado inicial razonable
    a0 = (2, 2)          # ambulancias: 2 en cada estación
    b0 = (1, 1)          # 1 cama libre en cada hospital
    e0 = (1, 1)          # una emergencia en cada zona
    t0 = 1               # tráfico medio
    s0 = (a0, b0, e0, t0)

    # 3) Simular episodio con política óptima
    print("\nSimulando episodio con política óptima (aprox):\n")
    simulate_episode(s0, policy_opt, steps=15)