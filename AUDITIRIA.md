# 📋 Auditoria do Protocolo Experimental e Verificações de Sanidade (PCC175)

Este documento registra todas as inconsistências, bugs de protocolo, premissas ocultas e verificações de sanidade realizadas nos arquivos fornecidos (`config.py`, `algorithms.py`, `metrics.py` e `run_experiment.py`) antes da execução oficial dos experimentos.

---

## 1. Bugs e Inconsistências de Protocolo Corrigidos

### 1.1. Orçamento desigual de avaliações no SPEA2 (`config.py`)
* **Problema encontrado:** No arquivo original, `POP_SIZE` era `100` para os três algoritmos, mas `N_GEN` estava configurado como `{"nsga2": 250, "spea2": 400, "gaws": 250}`. Como o critério de parada em `algorithms.py` usa gerações (`("n_gen", config.N_GEN[name])`), o **SPEA2** realizava $100 \times 400 = \mathbf{40.000}$ avaliações da função objetivo contra $\mathbf{25.000}$ do NSGA-II e do GA-WS, violando o orçamento justo exigido na Seção 3 do enunciado.
* **Correção aplicada:** Alterou-se `N_GEN["spea2"]` para `250` em `config.py`, igualando todos os algoritmos em $100 \times 250 = \mathbf{25.000}$ avaliações por execução.
* **Validação:** Confirmado nos logs experimentais (`results.csv`) que `n_eval == 25000` em todas as execuções dos três algoritmos.

### 1.2. Descarte de soluções extremas no cálculo do Hipervolume (`metrics.py`)
* **Problema encontrado:** O ponto de referência original `REF_POINT = np.array([1.0, 1.0])` combinado ao filtro estrito `Q = Q[np.all(Q < ref_point, axis=1)]` descartava soluções ótimas localizadas exatamente sobre os extremos da fronteira de Pareto real $(0, 1)$ e $(1, 0)$ (onde $f_1 = 1,0$ ou $f_2 = 1,0$). Nos testes preliminares do problema não convexo **ZDT2**, o GA-WS convergiu com alta precisão para o extremo (`GD ≈ 10⁻⁸`), mas recebeu `HV = 0.0` artificialmente.
* **Correção aplicada:** Ajustou-se `REF_POINT` para `np.array([1.1, 1.1])` em `metrics.py` (padrão consolidado na literatura ZDT), dominando estritamente toda a fronteira $P^*$ e seus extremos nos problemas ZDT1 a ZDT4.

---

## 2. Premissas Ocultas e Verificações de Sanidade (Sem Alteração de Código)

### 2.1. Contagem de avaliações e reavaliação final no GA-WS (`algorithms.py` e `config.py`)
* **O que foi verificado:** Na classe `WeightedSumProblem._evaluate`, o algoritmo genético mono-objetivo (`GA`) consome estritamente 25.000 avaliações da função objetivo minimizando a soma ponderada linear $F(x) = 0,5 f_1(x) + 0,5 f_2(x)$ (`WS_WEIGHTS = (0.5, 0.5)`).
* **Reavaliação pós-término:** Ao encerrar a evolução, `run_algorithm` executa `base.evaluate(res.pop.get("X"))` apenas para recuperar os dois objetivos originais $(f_1, f_2)$ da população final e extrair o conjunto não-dominado residual $Q$, sem interferir no processo de busca nem violar o orçamento de 25.000 avaliações.
* **Premissa implícita:** O GA-WS atua como uma busca escalar pontual com vetor de pesos fixo durante toda a execução e sem normalização prévia entre $f_1$ e $f_2$.

### 2.2. Simetria dos operadores genéticos (`algorithms.py`)
* **O que foi verificado:** Inspecionando os objetos instanciados pela biblioteca `pymoo==0.6.1.3`, confirmou-se que `NSGA2`, `SPEA2` e `GA` utilizam exatamente os mesmos operadores padrão de seleção de pais e variação:
  * **Seleção:** `TournamentSelection` (torneio binário)
  * **Cruzamento:** `SBX` (*Simulated Binary Crossover*, $p_c = 0,9$, $\eta_c = 15$)
  * **Mutação:** `PM` (*Polynomial Mutation*, $p_m = 0,9$, $\eta_m = 20$)
  * **Eliminação de duplicatas:** `DefaultDuplicateElimination`
* **Impacto:** Garante justiça experimental, isolando o efeito dos mecanismos de seleção ambiental (dominância + *crowding distance* no NSGA-II; força de dominância + densidade no SPEA2) e da escalarização (GA-WS).

### 2.3. Filtragem de $Q$, discretização de $P^*$ e ausência de normalização (`metrics.py` e `run_experiment.py`)
* **Filtragem prévia:** `metrics.py` não filtra dominância internamente; ele recebe o conjunto $Q$ já filtrado por `_nondominated(F)` em `algorithms.py` (remoção de duplicatas exatas via `np.unique` e retenção apenas da frente não-dominada), evitando distorções no denominador $|Q|$ do GD.
* **Fronteira de referência ($P^*$):** Obtida via `get_problem(prob).pareto_front()`, que retorna uma discretização uniforme de 100 pontos sobre a fronteira analítica real. Assim, o cálculo de $d_i$ no GD mede a distância euclidiana até a amostra discreta de 100 pontos de $P^*$.
* **Escala dos objetivos:** Tanto o GD quanto o HV são calculados no espaço original $(f_1, f_2)$ sem normalização prévia. No ZDT3, onde $f_1 \in [0, 0,8518]$ e $f_2 \in [-0,7734, 1,0]$, desvios em $f_2$ possuem maior peso relativo nas métricas.

### 2.4. Determinismo e reprodutibilidade das sementes (`run_experiment.py`)
* **O que foi verificado:** Definiu-se `seed_base = 4438017` (soma das matrículas da dupla). Para cada combinação de problema e algoritmo, as 30 execuções independentes utilizam as sementes determinísticas $\text{seed}_r = 4438017 + r$, com $r \in \{0, 1, \dots, 29\}$.
* **Validação:** Testou-se a geração de 30 execuções consecutivas e confirmou-se a unicidade das 30 sementes (`4438017` a `4438046`), o registro correto na coluna `seed` do CSV e a reprodutibilidade exata dos valores de `gd` e `hv`.