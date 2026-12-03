"""Medidas de qualidade: Generational Distance (GD) e Hipervolume (HV)."""
import numpy as np
from scipy.spatial.distance import cdist
from pymoo.indicators.hv import HV

# Ponto de referencia usado no calculo do hipervolume (domina estritamente P* em ZDT1-ZDT4)
REF_POINT = np.array([1.1, 1.1])


def gd(Q, P_star):
    """GD = sqrt(sum_i d_i^2) / |Q|, com d_i a distancia euclidiana (no espaco
    dos objetivos) entre a solucao i de Q e a solucao mais proxima em P*.
    Quanto menor, melhor."""
    Q = np.atleast_2d(Q)
    d = cdist(Q, P_star).min(axis=1)
    return float(np.sqrt(np.sum(d ** 2)) / len(Q))


def hypervolume(Q, ref_point=REF_POINT):
    """Hipervolume dominado por Q em relacao a ref_point (minimizacao).
    Quanto maior, melhor. Solucoes que nao dominam o ponto de referencia
    nao contribuem para o hipervolume."""
    Q = np.atleast_2d(Q)
    Q = Q[np.all(Q < ref_point, axis=1)]
    if len(Q) == 0:
        return 0.0
    return float(HV(ref_point=ref_point)(Q))
