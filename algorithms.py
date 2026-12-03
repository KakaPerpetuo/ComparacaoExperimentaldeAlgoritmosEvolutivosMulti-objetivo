"""Construcao e execucao dos algoritmos: NSGA-II, SPEA2 e GA-WS."""
import numpy as np
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.algorithms.moo.spea2 import SPEA2
from pymoo.algorithms.soo.nonconvex.ga import GA
from pymoo.core.problem import ElementwiseProblem
from pymoo.optimize import minimize
from pymoo.problems import get_problem
from pymoo.util.nds.non_dominated_sorting import NonDominatedSorting

import config


class WeightedSumProblem(ElementwiseProblem):
    """Transforma um problema multi-objetivo em mono-objetivo por soma ponderada."""

    def __init__(self, base, weights):
        super().__init__(n_var=base.n_var, n_obj=1, xl=base.xl, xu=base.xu)
        self.base = base
        self.w = np.asarray(weights, dtype=float)

    def _evaluate(self, x, out, *args, **kwargs):
        out["F"] = [float(self.w @ self.base.evaluate(x))]


def _nondominated(F):
    """Remove duplicatas e solucoes dominadas."""
    F = np.unique(np.atleast_2d(F), axis=0)
    idx = NonDominatedSorting().do(F, only_non_dominated_front=True)
    return F[idx]


def run_algorithm(name, problem_name, seed):
    """Executa um algoritmo em um problema.

    Retorna (Q, n_eval): Q = conjunto final de solucoes nao-dominadas no
    espaco dos objetivos; n_eval = numero de avaliacoes realizadas."""
    base = get_problem(problem_name)
    termination = ("n_gen", config.N_GEN[name])
    pop = config.POP_SIZE[name]

    if name == "nsga2":
        res = minimize(base, NSGA2(pop_size=pop), termination, seed=seed, verbose=False)
        F = res.F
    elif name == "spea2":
        res = minimize(base, SPEA2(pop_size=pop), termination, seed=seed, verbose=False)
        F = res.F
    elif name == "gaws":
        prob = WeightedSumProblem(base, config.WS_WEIGHTS)
        res = minimize(prob, GA(pop_size=pop), termination, seed=seed, verbose=False)
        # reavalia a populacao final nos objetivos originais
        F = base.evaluate(res.pop.get("X"))
    else:
        raise ValueError(f"Algoritmo desconhecido: {name}")
    
    n_eval = res.algorithm.evaluator.n_eval
    assert n_eval == 25000, f"Orçamento inválido para {name}: {n_eval} != 25000"
    return _nondominated(F), n_eval

    return _nondominated(F), res.algorithm.evaluator.n_eval
