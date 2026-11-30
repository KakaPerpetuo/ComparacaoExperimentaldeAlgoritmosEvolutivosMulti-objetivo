"""Executa o experimento completo e grava os resultados brutos em CSV.

Uso:
    python run_experiment.py --seed-base 12345
    python run_experiment.py --seed-base 12345 --runs 3 --problems zdt1   # teste rapido
"""
import argparse
import os

import numpy as np
import pandas as pd
from pymoo.problems import get_problem

import config
from algorithms import run_algorithm
from metrics import gd, hypervolume


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-base", type=int, required=True,
                    help="soma das matriculas do grupo")
    ap.add_argument("--runs", type=int, default=config.N_RUNS)
    ap.add_argument("--problems", nargs="+", default=config.PROBLEMS)
    ap.add_argument("--algorithms", nargs="+", default=config.ALGORITHMS)
    ap.add_argument("--out", default=config.OUT_DIR)
    args = ap.parse_args()

    os.makedirs(os.path.join(args.out, "fronts"), exist_ok=True)
    rows = []

    for prob in args.problems:
        P_star = get_problem(prob).pareto_front()
        for alg in args.algorithms:
            for r in range(args.runs):
                seed = args.seed_base + r
                Q, n_eval = run_algorithm(alg, prob, seed)
                rows.append(dict(problem=prob, algorithm=alg, run=r, seed=seed,
                                 n_eval=n_eval, n_sol=len(Q),
                                 gd=gd(Q, P_star), hv=hypervolume(Q)))
                np.savetxt(os.path.join(args.out, "fronts", f"{prob}_{alg}_{r}.csv"),
                           Q, delimiter=",")
            print(f"[ok] {prob} / {alg}: {args.runs} execucoes")

    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(args.out, "results.csv"), index=False)
    print(f"Resultados gravados em {os.path.join(args.out, 'results.csv')}")


if __name__ == "__main__":
    main()
