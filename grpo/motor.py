"""GRPO tabular con recompensa terminal en un lago determinista de 4 × 4.

El objetivo se maximiza. Cada grupo conserva las probabilidades con las que
se jugaron sus partidas. El gradiente analítico es visible término a término.
El motor y sus pruebas solo requieren la biblioteca estándar de Python.
"""

from copy import deepcopy
from math import exp, isfinite, log, sqrt
from random import Random
from statistics import median


MAPA = ("SFFF", "FHFH", "FFFH", "HFFG")
STATES = [s for s in range(16) if MAPA[s // 4][s % 4] in "SF"]
INDEX = {state: row for row, state in enumerate(STATES)}
ACTIONS = ["Izquierda", "Abajo", "Derecha", "Arriba"]
MOVES = [(0, -1), (1, 0), (0, 1), (-1, 0)]
DEFAULTS = {
    "start": 13, "horizon": 6, "group_size": 8, "epochs": 3,
    "lr": 0.1, "epsilon": 0.2, "beta": 0.01, "optimizer": "adam",
    "seed": 3, "eval_n": 100,
}
RANGES = {
    "seed": (0, 2**32 - 1), "horizon": (1, 50), "group_size": (2, 32),
    "epochs": (1, 8), "eval_n": (10, 1000), "lr": (0.0001, 0.5),
    "epsilon": (0.001, 1.0), "beta": (0.0, 5.0),
}


def bounded_integer(value, low, high, field):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{field} debe ser un entero entre {low} y {high}.")
    return value


def config_for(settings=None):
    if settings is None:
        return DEFAULTS.copy()
    if not isinstance(settings, dict) or set(settings).difference(DEFAULTS):
        raise ValueError("Se recibió una configuración desconocida.")
    config = {**DEFAULTS, **settings}
    if type(config["start"]) is not int or config["start"] not in INDEX:
        raise ValueError("La salida debe ser una casilla transitable.")
    if config["optimizer"] not in ("adam", "sgd"):
        raise ValueError("Elige adam o sgd.")
    for name, (low, high) in RANGES.items():
        value = config[name]
        if isinstance(DEFAULTS[name], int):
            bounded_integer(value, low, high, name)
        elif (type(value) not in (int, float) or not low <= value <= high
              or not isfinite(value)):
            raise ValueError(f"{name} debe ser un número entre {low} y {high}.")
    return config


def zeros():
    return [[0.0] * len(ACTIONS) for _ in STATES]


def softmax(theta):
    policy = []
    for row in theta:
        peak = max(row)
        weights = [exp(logit - peak) for logit in row]
        total = sum(weights)
        policy.append([weight / total for weight in weights])
    return policy


def transition(state, action):
    dy, dx = MOVES[action]
    y = min(3, max(0, state // 4 + dy))
    x = min(3, max(0, state % 4 + dx))
    return 4 * y + x


def sample_path(policy, start, horizon, rng):
    state = start
    states = [state]
    actions = []
    outcome = "limit"
    for _ in range(horizon):
        draw = rng.random()
        cumulative = 0.0
        for action, probability in enumerate(policy[INDEX[state]]):
            cumulative += probability
            if draw < cumulative:
                break
        state = transition(state, action)
        states.append(state)
        actions.append(action)
        tile = MAPA[state // 4][state % 4]
        if tile in "GH":
            outcome = "goal" if tile == "G" else "hole"
            break
    return {"states": states, "actions": actions,
            "reward": int(outcome == "goal"), "outcome": outcome}


def relative_advantages(paths):
    rewards = [path["reward"] for path in paths]
    mean = sum(rewards) / len(rewards)
    std = sqrt(sum((reward - mean)**2 for reward in rewards) / len(rewards))
    advantages = [(reward - mean) / std if std else 0.0 for reward in rewards]
    return mean, std, advantages


def inference_experiment(state, policy_name, k, example=0):
    """Mide selectores en las mismas consultas, usando una copia congelada.

    La clave por (consulta, candidato) conserva prefijos al cambiar K y permite
    emparejar checkpoints. Los sorteos del selector tienen un flujo propio.
    """
    if policy_name not in ("initial", "current"):
        raise ValueError("Elige la política inicial o la actual.")
    if type(k) is not int or k not in (1, 2, 4, 8):
        raise ValueError("K debe ser 1, 2, 4 u 8.")
    c = state["config"]
    n = c["eval_n"]
    bounded_integer(example, 0, n - 1, "Índice de consulta")
    policy = state["ref_policy"] if policy_name == "initial" else state["policy"]
    base = f"inferencia-v1/{c['seed']}/{c['start']}/{c['horizon']}"
    first_wins = random_wins = coverage = first_moves = moves = candidate_wins = 0
    queries = []
    for i in range(n):
        paths = [sample_path(policy, c["start"], c["horizon"], Random(f"{base}/{i}/{j}"))
                 for j in range(k)]
        # El verificador observa la llegada al estado meta. Si varias rutas
        # empatan, entrega la primera de ellas, incluso cuando todas fallan.
        verified = max(range(k), key=lambda j: paths[j]["reward"])
        picked = Random(f"{base}/{i}/selector").randrange(k)
        rewards = [p["reward"] for p in paths]
        lengths = [len(p["actions"]) for p in paths]
        first_wins += rewards[0]
        random_wins += rewards[picked]
        coverage += rewards[verified]
        candidate_wins += sum(rewards)
        moves += sum(lengths)
        first_moves += lengths[0]
        queries.append({"rewards": rewards, "moves": lengths, "random": picked,
                        "verified": verified})
        if i == example:
            sample = paths
    return {
        "format": "grpo-inferencia/1", "seed": c["seed"], "start": c["start"],
        "horizon": c["horizon"], "k": k, "n": n, "policy": policy_name,
        "single_step_exact": (sum(p for a, p in enumerate(policy[INDEX[c["start"]]])
                                  if transition(c["start"], a) == 15)
                              if c["horizon"] == 1 else None),
        "checkpoint": {"group": state["group"], "epoch": state["epoch"],
                       "phase": state["phase"]}, "states": state["states"],
        "action_order": state["actions"], "frozen_probabilities": policy,
        "wins": {"first": first_wins, "random": random_wins, "verified": coverage},
        "coverage": coverage, "candidate_wins": candidate_wins,
        "cost": {"first_moves": first_moves, "all_moves": moves, "routes": n*k,
                 "outcome_checks": n*k},
        "example": example, "example_paths": sample, "queries": queries,
    }


def objective(theta, old_policy, paths, advantages, epsilon, beta):
    """Fija datos, ventajas, referencia y política de muestreo al derivar J.

    Devuelve el detalle por movimiento y el gradiente de ascenso. Los dos
    vectores de contribución de cada movimiento ya incluyen su peso 1/(G*T).
    La referencia uniforme permanece fija durante todo el entrenamiento.
    """
    policy = softmax(theta)
    kl_by_state = []
    kl_parts = []
    kl_derivatives = []
    for probabilities in policy:
        # log(p/q) = log(4p) para q uniforme. El límite de p*log(p) en 0 es 0.
        logs = [log(p * len(ACTIONS)) if p else 0.0 for p in probabilities]
        parts = [p * d for p, d in zip(probabilities, logs)]
        kl = sum(parts)
        kl_parts.append(parts)
        kl_by_state.append(kl)
        kl_derivatives.append([p * (d - kl) for p, d in zip(probabilities, logs)])

    gradient = zeros()
    surrogate = mean_kl = 0.0
    rows = []
    for path, advantage in zip(paths, advantages):
        steps = []
        weight = 1 / (len(paths) * len(path["actions"]))
        for state, action in zip(path["states"], path["actions"]):
            row = INDEX[state]
            probabilities = policy[row]
            probability = probabilities[action]
            old_probability = old_policy[row][action]
            ratio = probability / old_probability
            clipped_ratio = min(1 + epsilon, max(1 - epsilon, ratio))
            raw = ratio * advantage
            clipped = clipped_ratio * advantage
            term = min(raw, clipped)
            # En el punto de quiebre exacto elegimos el subgradiente de la
            # rama lineal. Fuera de él, solo hay meseta si gana la rama clip.
            active_clip = clipped < raw
            slope = 0.0 if active_clip else raw
            kl = kl_by_state[row]
            grad_policy = []
            grad_penalty = []
            for j, p_j in enumerate(probabilities):
                # d log(pi(a|s))/d theta[s,j] = 1{a=j} - pi(j|s)
                ascent = weight * slope * (int(j == action) - p_j)
                penalty = -weight * beta * kl_derivatives[row][j]
                grad_policy.append(ascent)
                grad_penalty.append(penalty)
                gradient[row][j] += ascent + penalty
            surrogate += weight * term
            mean_kl += weight * kl
            steps.append({
                "s": state, "a": action, "old_p": old_probability, "p": probability,
                "ratio": ratio, "clipped_ratio": clipped_ratio, "raw": raw,
                "clipped": clipped, "term": term, "kl": kl, "score": term - beta * kl,
                "active_clip": active_clip, "weight": weight, "kl_parts": kl_parts[row],
                "grad_policy": grad_policy,
                "grad_penalty": grad_penalty,
            })
        rows.append(steps)
    return {
        "objective": surrogate - beta * mean_kl, "surrogate": surrogate,
        "kl": mean_kl, "rows": rows,
    }, gradient


def wilson95(wins, n):
    z = 1.959963984540054
    p = wins / n
    scale = 1 + z*z / n
    center = (p + z*z / (2*n)) / scale
    margin = z * sqrt(p*(1-p)/n + z*z/(4*n*n)) / scale
    return (0.0 if wins == 0 else max(0.0, center - margin),
            1.0 if wins == n else min(1.0, center + margin))


class Lab:
    """Sesión de un estudiante. step ejecuta una fase, run_groups llega a una evaluación."""

    def __init__(self, config=None):
        self.config = config_for(config)
        self.rng = Random(self.config["seed"])
        self.theta = zeros()
        self.ref_policy = softmax(self.theta)
        self.old_policy = None
        self.paths = []
        self.advantages = []
        self.mean = self.std = None
        self.epochs = []
        self.phase = "initial"
        self.group = self.epoch = self.completed = 0
        self.moment = zeros()
        self.second_moment = zeros()
        self.optimizer_steps = 0
        self.pending_gradient = None
        self.history = [self._evaluate()]

    def _evaluate(self):
        c = self.config
        # La evaluación tiene un flujo independiente por semilla y checkpoint.
        rng = Random(f"evaluacion-grpo/{c['seed']}/{self.group}")
        policy = softmax(self.theta)
        wins = sum(sample_path(policy, c["start"], c["horizon"], rng)["reward"]
                   for _ in range(c["eval_n"]))
        lo, hi = wilson95(wins, c["eval_n"])
        return {
            "group": self.group, "wins": wins, "n": c["eval_n"],
            "rate": wins / c["eval_n"], "lo": lo, "hi": hi,
            "train_wins": sum(path["reward"] for path in self.paths),
            "train_n": len(self.paths), "mean_return": self.mean,
        }

    def _sample(self):
        c = self.config
        self.group += 1
        self.epoch = 0
        self.old_policy = softmax(self.theta)
        self.paths = [sample_path(self.old_policy, c["start"], c["horizon"], self.rng)
                      for _ in range(c["group_size"])]
        self.advantages = []
        self.epochs = []
        self.pending_gradient = None
        self.mean = self.std = None
        self.phase = "sample"

    def _calculate_objective(self):
        self.epoch += 1
        terms, self.pending_gradient = self._terms()
        terms.update({
            "epoch": self.epoch, "theta_before": deepcopy(self.theta),
            "policy_before": softmax(self.theta), "gradient": None, "delta": None,
            "theta_after": None, "policy_after": None, "objective_after": None,
            "optimizer_step": None, "m_hat": None, "v_hat": None,
        })
        self.epochs.append(terms)
        self.phase = "objective"

    def _terms(self):
        return objective(self.theta, self.old_policy, self.paths, self.advantages,
                         self.config["epsilon"], self.config["beta"])

    def _update(self):
        self.optimizer_steps += 1
        delta = zeros()
        lr = self.config["lr"]
        use_adam = self.config["optimizer"] == "adam"
        first_corrected = zeros() if use_adam else None
        second_corrected = zeros() if use_adam else None
        # Adam conserva sus momentos entre épocas y grupos de esta sesión.
        for i, derivatives in enumerate(self.pending_gradient):
            for j, g in enumerate(derivatives):
                step = lr * g
                if use_adam:
                    m = self.moment[i][j] = 0.9*self.moment[i][j] + 0.1*g
                    v = self.second_moment[i][j] = 0.999*self.second_moment[i][j] + 0.001*g*g
                    m_hat = m / (1 - 0.9**self.optimizer_steps)
                    v_hat = v / (1 - 0.999**self.optimizer_steps)
                    first_corrected[i][j] = m_hat
                    second_corrected[i][j] = v_hat
                    step = lr * m_hat / (sqrt(v_hat) + 1e-8)
                self.theta[i][j] += step
                delta[i][j] = step
        after, _ = self._terms()
        self.epochs[-1].update({
            "delta": delta, "theta_after": deepcopy(self.theta),
            "policy_after": softmax(self.theta), "objective_after": after["objective"],
            "optimizer_step": self.optimizer_steps,
            "m_hat": first_corrected, "v_hat": second_corrected,
        })
        self.phase = "update"

    def _advance(self):
        if self.phase in ("initial", "evaluation"):
            self._sample()
        elif self.phase == "sample":
            self.mean, self.std, self.advantages = relative_advantages(self.paths)
            self.phase = "advantages"
        elif self.phase == "advantages" or (
                self.phase == "update" and self.epoch < self.config["epochs"]):
            self._calculate_objective()
        elif self.phase == "objective":
            self.epochs[-1]["gradient"] = self.pending_gradient
            self.phase = "gradient"
        elif self.phase == "gradient":
            self._update()
        else:
            self.history.append(self._evaluate())
            self.completed = self.group
            self.phase = "evaluation"

    def step(self):
        self._advance()
        return self.snapshot()

    def _complete(self, groups):
        target = self.completed + groups
        while self.completed < target:
            self._advance()

    def run_groups(self, n):
        """Completa n grupos contando uno en curso, si existe."""
        self._complete(bounded_integer(n, 1, 200, "grupos"))
        return self.snapshot()

    def snapshot(self):
        return deepcopy({
            "config": self.config, "states": STATES, "actions": ACTIONS,
            "phase": self.phase, "group": self.group, "epoch": self.epoch,
            "theta": self.theta, "policy": softmax(self.theta),
            "old_policy": self.old_policy, "ref_policy": self.ref_policy,
            "paths": self.paths, "advantages": self.advantages,
            "mean": self.mean, "std": self.std, "epochs": self.epochs,
            "history": self.history, "completed": self.completed,
        })


def replicate(config, seeds, groups):
    """Controles idénticos para todas las semillas. Tasas e intervalos entre 0 y 1."""
    groups = bounded_integer(groups, 1, 200, "grupos")
    if not isinstance(seeds, (range, list, tuple)) or not 1 <= len(seeds) <= 20:
        raise ValueError("Se requieren entre 1 y 20 semillas.")
    c = config_for(config)
    runs = []
    seen = set()
    for seed in seeds:
        bounded_integer(seed, *RANGES["seed"], "semilla")
        if seed in seen:
            raise ValueError("Usa semillas distintas para las réplicas.")
        seen.add(seed)
        lab = Lab({**c, "seed": seed})
        lab._complete(groups)
        runs.append({"seed": seed, "history": lab.history})
    return {
        "groups": groups, "seeds": list(seeds), "runs": runs,
        "median_initial": median(run["history"][0]["rate"] for run in runs),
        "median_final": median(run["history"][-1]["rate"] for run in runs),
    }
