"""Configuracao dos experimentos - PCC175 (Pratica: comparacao de MOEAs)."""

# Problemas de teste (2 objetivos, minimizacao)
PROBLEMS = ["zdt1", "zdt2", "zdt3", "zdt4"]

# Algoritmos avaliados
ALGORITHMS = ["nsga2", "spea2", "gaws"]

# Numero de execucoes independentes por combinacao algoritmo x problema
N_RUNS = 30

# Tamanho da populacao de cada algoritmo
POP_SIZE = {"nsga2": 100, "spea2": 100, "gaws": 100}

# Numero de geracoes de cada algoritmo (100 ind * 250 ger = 25.000 avaliacoes)
N_GEN = {"nsga2": 250, "spea2": 250, "gaws": 250}

# Pesos da soma ponderada usada pelo GA-WS (um peso por objetivo)
WS_WEIGHTS = (0.5, 0.5)

# Diretorio de saida dos resultados
OUT_DIR = "results"
