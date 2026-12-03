"""equal_cost.py — os braços que refazem uma comparação com o mesmo número de lutas.

A bateria iguala os algoritmos por população e número de gerações, e com isso o NSGA-II
simula o dobro das lutas do AG escalar, e o híbrido uma vez e meia (`search_cost`). Uma
VANTAGEM medida assim pode estar medindo custo. Cada braço daqui roda um algoritmo com as
gerações que igualam exatamente as avaliações da população de outro braço da bateria,
com a amostra do protocolo, e responde a uma pergunta:

  ga     o AG escalar com o custo do híbrido: a identidade que o híbrido ganha do AG
         escalar sobrevive quando o AG recebe as mesmas lutas?
  nsga2  o NSGA-II com o custo do AG escalar: a identidade que o NSGA-II ganha do AG
         escalar sobrevive com metade das lutas?

As gerações saem de `search_cost.generations_matching`, a mesma conta da tabela de custo,
e não são escritas à mão. O único desvio de cada braço é o número de gerações, e é ele que
dá o nome ao artefato em `results/controls/`; o braço igualado fica registrado no corpo.
A comparação é a do `compare_algorithms`, que pareia braços de mesmo custo.

Uso:
    py -m src.experiments.equal_cost ga      # AG escalar com o custo do híbrido
    py -m src.experiments.equal_cost nsga2   # NSGA-II com o custo do AG escalar
"""

from __future__ import annotations

import argparse
import json

from src.engine.config import (
    MAX_GENERATIONS,
    MULTI_RUN_N_SEEDS,
    MULTI_RUN_SEED_START,
    MULTI_RUN_SIMS,
    POPULATION_SIZE,
)
from src.engine.hybrid import HYBRID_SPLIT
from src.engine.paths import CONTROLS_DIR, PROJECT_ROOT
from src.engine.provenance import override_budget, stamp
from src.experiments.multi_run import HEADLINE_REPRESENTATIVE, aggregate_algorithm
from src.experiments.search_cost import generations_matching, population_evaluations

# braço → (algoritmo que roda, braço da bateria cujo custo ele iguala)
ARMS = {
    "ga":    ("ga", "hybrid"),
    "nsga2": ("nsga2", "ga"),
}


def matched_budget(arm: str) -> dict:
    """O orçamento do braço: as gerações que igualam as avaliações do braço de referência,
    rodado com o orçamento da bateria."""
    algorithm, reference = ARMS[arm]
    split = HYBRID_SPLIT if reference == "hybrid" else None
    evaluations = population_evaluations(reference, POPULATION_SIZE, MAX_GENERATIONS, split)
    return {
        "algorithm": algorithm,
        "n_generations": generations_matching(algorithm, evaluations, POPULATION_SIZE),
        "matched_cost": {
            "reference": reference,
            "reference_generations": MAX_GENERATIONS,
            "reference_hybrid_split": split,
            "population_evaluations": evaluations,
        },
    }


def parse_args():
    parser = argparse.ArgumentParser(description="Braços de mesmo custo em lutas simuladas")
    parser.add_argument("arm", choices=sorted(ARMS),
                        help="ga: o AG escalar com o custo do híbrido; "
                             "nsga2: o NSGA-II com o custo do AG escalar")
    return parser.parse_args()


def main() -> None:
    budget = matched_budget(parse_args().arm)
    algorithm, n_generations = budget["algorithm"], budget["n_generations"]
    matched = budget["matched_cost"]
    print(f"\n  MESMO CUSTO — {algorithm} com {n_generations} gerações = "
          f"{matched['population_evaluations']:,} avaliações da população, as do braço "
          f"'{matched['reference']}' com {matched['reference_generations']} gerações")

    override_budget(POPULATION_SIZE, n_generations, algorithm)
    seeds = list(range(MULTI_RUN_SEED_START, MULTI_RUN_SEED_START + MULTI_RUN_N_SEEDS))
    result = aggregate_algorithm(algorithm, seeds, MULTI_RUN_SIMS, HEADLINE_REPRESENTATIVE,
                                 pop_size=POPULATION_SIZE, n_generations=n_generations)
    result["matched_cost"] = matched

    path = CONTROLS_DIR / f"multi_run_{algorithm}_gen{n_generations}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({"provenance": stamp(tool=__spec__.name), **result}, fh, indent=2,
                  ensure_ascii=False)
    print(f"\n  Salvo em {path.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
