# 📋 Quadro Kanban — Prática PCC175 (Comparação de MOEAs)

> **Como usar no GitHub Projects:**
> 1. **Via Interface Web (Tasklist):** Crie uma *Issue* no repositório do grupo, cole o conteúdo da seção **Tasklist para GitHub Projects** abaixo e clique no botão **"Convert to issue"** ao lado de cada item para enviá-los diretamente para o seu board.
> 2. **Via Terminal (GitHub CLI):** Rode o script da seção **Automação via GitHub CLI** para criar todas as issues e adicioná-las automaticamente ao projeto.

---

## 📌 Tasklist para GitHub Projects

### Épico 1: Configuração e Auditoria de Código (2,0 pts)
- [ ] **[SETUP-01] Configurar ambiente Python:** Criar venv (Python >= 3.10) e instalar `requirements.txt` (`pymoo`, `numpy`, `scipy`, `pandas`, `matplotlib`).
- [ ] **[SETUP-02] Executar teste piloto (Smoke Test):** Rodar `run_experiment.py` com poucas execuções em um problema para validar o fluxo e estimar o tempo total.
- [ ] **[AUDIT-01] Auditar orçamento de avaliações:** Verificar em `config.py`, `algorithms.py` e `run_experiment.py` se NSGA-II, SPEA2 e GA-WS respeitam estritamente **25.000 avaliações** da função objetivo (população = 100).
- [ ] **[AUDIT-02] Auditar algoritmos e operadores:** Revisar `algorithms.py` para confirmar implementações de NSGA-II, SPEA2 e GA-WS (soma ponderada) conforme a Aula 05/06.
- [ ] **[AUDIT-03] Auditar cálculo de métricas:** Analisar `metrics.py` para verificar filtragem de soluções não-dominadas ($Q$), normalização, ponto de referência do HV e obtenção de $P^*$ via `get_problem(nome).pareto_front()`.
- [ ] **[AUDIT-04] Configurar sementes (Reprodutibilidade):** Definir `seed_base` como a soma das matrículas da dupla e garantir 30 sementes distintas e determinísticas por combinação algoritmo $\times$ problema.
- [ ] **[AUDIT-05] Documentar verificações e correções:** Registrar todas as inconsistências encontradas no código fornecido e as correções aplicadas (base para a Pergunta 4).

### Épico 2: Execução Experimental (2,0 pts)
- [ ] **[EXP-01] Rodar experimentos para ZDT1 (Convexa):** Executar 30 rodadas para NSGA-II, SPEA2 e GA-WS e salvar CSVs brutos.
- [ ] **[EXP-02] Rodar experimentos para ZDT2 (Não convexa):** Executar 30 rodadas para os 3 algoritmos e salvar CSVs brutos.
- [ ] **[EXP-03] Rodar experimentos para ZDT3 (Desconexa):** Executar 30 rodadas para os 3 algoritmos e salvar CSVs brutos.
- [ ] **[EXP-04] Rodar experimentos para ZDT4 (Multimodal):** Executar 30 rodadas para os 3 algoritmos e salvar CSVs brutos.
- [ ] **[EXP-05] Validar integridade dos CSVs:** Conferir se todos os 12 pares contêm 30 execuções, sementes registradas, número exato de avaliações (25.000), GD, HV e o conjunto $Q$ final.

### Épico 3: Análise Estatística e Visualização (3,0 pts)
- [ ] **[STAT-01] Calcular estatísticas descritivas:** Extrair mediana, IQR, média e desvio-padrão de GD e HV por par algoritmo $\times$ problema em `analysis_template.ipynb`.
- [ ] **[STAT-02] Executar testes de Mann-Whitney:** Aplicar Wilcoxon rank-sum par a par ($\alpha = 0,05$) para GD e HV em cada problema.
- [ ] **[STAT-03] Gerar tabelas comparativas:** Formatar 4 tabelas (uma por problema ZDT) com mediana, IQR e resultados dos testes estatísticos.
- [ ] **[VIS-01] Produzir boxplots:** Gerar gráficos boxplot de GD e HV por problema comparando os três algoritmos.
- [ ] **[VIS-02] Plotar Fronteiras de Pareto:** Plotar o conjunto $Q$ da execução mediana de cada algoritmo sobre a fronteira real $P^*$ para os 4 problemas.

### Épico 4: Redação do Relatório — Máx. 6 Páginas (2,0 pts)
- [ ] **[DOC-01] Estruturar template do relatório:** Configurar layout (ex.: LaTeX) respeitando o limite rígido de **6 páginas**.
- [ ] **[DOC-02] Redigir Metodologia e Auditoria (Perguntas 3 e 4):** Detalhar protocolo, `seed_base`, escolhas/hipóteses das métricas e verificações de sanidade realizadas.
- [ ] **[DOC-03] Redigir Análise dos Resultados (Perguntas 1 e 5):** Discutir melhor algoritmo por métrica/problema (convergência vs. diversidade) e comportamento em ZDT1/ZDT2 vs. ZDT4 (escalar vs. populacional).
- [ ] **[DOC-04] Redigir Discussão Crítica e Conclusão (Perguntas 2 e 6):** Avaliar suficiência isolada de GD/HV (unárias vs. binárias), recomendar algoritmo para fronteira desconhecida e apontar limitações.

### Épico 5: Revisão, Entrega e Defesa Oral (1,0 pt)
- [ ] **[REV-01] Revisão cruzada (Dupla):** Validar textos, numeração de figuras/tabelas, reprodutibilidade do código e limite de 6 páginas.
- [ ] **[PKG-01] Empacotar arquivos de entrega:** Reunir PDF final, código-fonte limpo e resultados brutos (CSV).
- [ ] **[DEF-01] Preparar defesa oral (5–10 min):** Simular apresentação de cada número, tabela e gráfico para que ambos os integrantes dominem todo o trabalho.

---

## ⚙️ Automação via GitHub CLI (Opcional)

Caso queiram criar todas as issues automaticamente no repositório via terminal (substitua `NUMERO_PROJETO` e `USUARIO_OU_ORG` pelos dados do seu projeto):

```bash
# 1. Criar labels dos Épicos
gh label create "epico-1-auditoria" --color "0E8A16" --description "Setup e auditoria de código"
gh label create "epico-2-experimentos" --color "1D76DB" --description "Execuções ZDT1-ZDT4"
gh label create "epico-3-estatistica" --color "5319E7" --description "Testes estatísticos e gráficos"
gh label create "epico-4-relatorio" --color "D93F0B" --description "Redação do PDF (máx 6 págs)"
gh label create "epico-5-entrega" --color "FBCA04" --description "Revisão e defesa oral"

# 2. Exemplo de criação em lote (adicione --project "NOME_DO_PROJETO" se desejar vincular direto)
gh issue create --title "[SETUP-01] Configurar ambiente Python" --body "Criar venv (Python >= 3.10) e instalar requirements.txt." --label "epico-1-auditoria"
gh issue create --title "[SETUP-02] Executar teste piloto (Smoke Test)" --body "Rodar run_experiment.py com poucas execuções para validar fluxo." --label "epico-1-auditoria"
gh issue create --title "[AUDIT-01] Auditar orçamento de avaliações" --body "Verificar limite estrito de 25.000 avaliações (pop=100) em config.py, algorithms.py e run_experiment.py." --label "epico-1-auditoria"
gh issue create --title "[AUDIT-02] Auditar algoritmos e operadores" --body "Revisar NSGA-II, SPEA2 e GA-WS em algorithms.py." --label "epico-1-auditoria"
gh issue create --title "[AUDIT-03] Auditar cálculo de métricas" --body "Analisar metrics.py (GD, HV, ponto de referência, filtragem de Q e P*)." --label "epico-1-auditoria"
gh issue create --title "[AUDIT-04] Configurar sementes (Reprodutibilidade)" --body "Definir seed_base (soma das matrículas) e garantir 30 sementes distintas." --label "epico-1-auditoria"
gh issue create --title "[AUDIT-05] Documentar verificações e correções" --body "Listar bugs/inconsistências e correções aplicadas (Pergunta 4)." --label "epico-1-auditoria"

gh issue create --title "[EXP-01] Rodar experimentos ZDT1" --body "30 rodadas para NSGA-II, SPEA2 e GA-WS + salvar CSVs." --label "epico-2-experimentos"
gh issue create --title "[EXP-02] Rodar experimentos ZDT2" --body "30 rodadas para NSGA-II, SPEA2 e GA-WS + salvar CSVs." --label "epico-2-experimentos"
gh issue create --title "[EXP-03] Rodar experimentos ZDT3" --body "30 rodadas para NSGA-II, SPEA2 e GA-WS + salvar CSVs." --label "epico-2-experimentos"
gh issue create --title "[EXP-04] Rodar experimentos ZDT4" --body "30 rodadas para NSGA-II, SPEA2 e GA-WS + salvar CSVs." --label "epico-2-experimentos"
gh issue create --title "[EXP-05] Validar integridade dos CSVs" --body "Conferir 30 execuções, sementes, 25k avaliações, GD, HV e Q." --label "epico-2-experimentos"

gh issue create --title "[STAT-01] Calcular estatísticas descritivas" --body "Mediana, IQR, média e desvio-padrão de GD e HV." --label "epico-3-estatistica"
gh issue create --title "[STAT-02] Executar testes de Mann-Whitney" --body "Wilcoxon rank-sum par a par (alpha = 0,05) por problema e métrica." --label "epico-3-estatistica"
gh issue create --title "[STAT-03] Gerar tabelas comparativas" --body "4 tabelas (ZDT1-ZDT4) com mediana, IQR e significância." --label "epico-3-estatistica"
gh issue create --title "[VIS-01] Produzir boxplots" --body "Boxplots de GD e HV por problema." --label "epico-3-estatistica"
gh issue create --title "[VIS-02] Plotar Fronteiras de Pareto" --body "Plotar Q da execução mediana sobre P* para ZDT1-ZDT4." --label "epico-3-estatistica"

gh issue create --title "[DOC-01] Estruturar template do relatório" --body "Configurar layout com limite estrito de 6 páginas." --label "epico-4-relatorio"
gh issue create --title "[DOC-02] Redigir Metodologia e Auditoria (P3 e P4)" --body "Protocolo, seed_base, hipóteses das métricas e sanidade." --label "epico-4-relatorio"
gh issue create --title "[DOC-03] Redigir Análise dos Resultados (P1 e P5)" --body "Convergência vs diversidade e ZDT1/2 vs ZDT4." --label "epico-4-relatorio"
gh issue create --title "[DOC-04] Redigir Discussão Crítica e Conclusão (P2 e P6)" --body "Unárias vs binárias, recomendação e limitações." --label "epico-4-relatorio"

gh issue create --title "[REV-01] Revisão cruzada (Dupla)" --body "Conferir texto, figuras, tabelas, reprodutibilidade e limite de 6 páginas." --label "epico-5-entrega"
gh issue create --title "[PKG-01] Empacotar arquivos de entrega" --body "Organizar PDF, código-fonte e CSVs brutos." --label "epico-5-entrega"
gh issue create --title "[DEF-01] Preparar defesa oral (5–10 min)" --body "Simular explicação de números, figuras e código pela dupla." --label "epico-5-entrega"
```