# PCC175 - Pratica: comparacao experimental de MOEAs

Instalacao:

    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt

Teste rapido (poucas execucoes):

    python run_experiment.py --seed-base 12345 --runs 3 --problems zdt1

Experimento completo (use a soma das matriculas do grupo como seed-base):

    python run_experiment.py --seed-base <SOMA_DAS_MATRICULAS>

Depois abra `analysis_template.ipynb` para tabelas, testes e graficos.
O codigo e entregue como esta; leia o enunciado para as regras do protocolo.
