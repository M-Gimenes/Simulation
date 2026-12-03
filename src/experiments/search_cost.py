"""search_cost.py — quanto cada braço gasta na busca, em avaliações de elenco e em lutas.

Os braços da bateria são igualados por **população e número de gerações**, não por custo.
Com a rotação do stream, o AG escalar reavalia a população inteira a cada geração, e o
NSGA-II reavalia pais e filhos juntos, porque a ordenação compara os dois num mesmo
conjunto: o NSGA-II faz o dobro das avaliações do AG escalar, e o híbrido, que dá metade
das gerações a cada fase, uma vez e meia. Este módulo é a contabilidade exata desse
custo, derivada da estrutura dos laços (`ga.run`, `nsga2.run`, `hybrid.run`) e conferida
contra eles em `test_search_cost`:

  • avaliações da população — o custo da busca:
      AG escalar   pop × (G + 1)     a população inicial e uma por geração;
      NSGA-II      pop × (2G + 1)    a população inicial, e pais e filhos por geração;
      híbrido      o NSGA-II com ⌊split·G⌋ gerações mais o AG escalar com o resto, que
                   reavalia a população recebida da primeira fase;
  • reavaliações do melhor — o AG escalar reavalia o melhor elenco para o gate de
    convergência quando ele muda: no máximo G + 2 por fase escalar;
  • confirmações de convergência — cada disparo do gate custa uma avaliação com
    `SIMS_CONVERGENCE_CHECK` lutas por par; os disparos estão gravados no artefato.

Cada avaliação simula os pares do round-robin com `SIMS_PER_MATCHUP` lutas. A
reavaliação independente do `multi_run` e as métricas de identidade ficam de fora: são
medição, não busca, e custam o mesmo em todos os braços.

Uso:
    py -m src.experiments.search_cost       # tabela de todos os braços → results/cost/
"""

from __future__ import annotations

import json
import statistics
from math import comb
from pathlib import Path
from typing import List, Optional

from src.engine.archetypes import ARCHETYPE_ORDER
from src.engine.config import SIMS_CONVERGENCE_CHECK, SIMS_PER_MATCHUP
from src.engine.paths import (
    CONTROLS_DIR,
    COST_PATH,
    MULTI_RUN_DIR,
    MULTI_RUN_GA_PATH,
    PROJECT_ROOT,
)
from src.engine.provenance import refuse_if_stale, stamp

PAIRS = comb(len(ARCHETYPE_ORDER), 2)

# Populações inteiras que cada algoritmo avalia por geração: o AG escalar a população
# nova; o NSGA-II os filhos e, reavaliados no stream novo, os pais.
_POPULATIONS_PER_GENERATION = {"ga": 1, "nsga2": 2}


def pareto_generations(n_generations: int, hybrid_split: float) -> int:
    """Gerações da fase de Pareto do híbrido — a mesma conta de `hybrid.run`."""
    return int(n_generations * hybrid_split)


def population_evaluations(algorithm: str, pop_size: int, n_generations: int,
                           hybrid_split: Optional[float] = None) -> int:
    """Avaliações de elenco que a busca faz sobre a população, exatas."""
    if algorithm == "hybrid":
        if hybrid_split is None:
            raise ValueError("o custo do híbrido depende da repartição: passe `hybrid_split`")
        pareto = pareto_generations(n_generations, hybrid_split)
        return (population_evaluations("nsga2", pop_size, pareto)
                + population_evaluations("ga", pop_size, n_generations - pareto))
    per_generation = _POPULATIONS_PER_GENERATION[algorithm]
    return pop_size * (per_generation * n_generations + 1)


def best_reevaluations(algorithm: str, n_generations: int,
                       hybrid_split: Optional[float] = None) -> int:
    """Teto das reavaliações do melhor elenco em `ga.run`: uma antes do laço, uma por
    geração em que o melhor muda e uma ao fim. Com o stream trocando a cada geração, o
    melhor muda em praticamente todas, e o teto é o valor. O NSGA-II não tem gate."""
    if algorithm == "nsga2":
        return 0
    if algorithm == "hybrid":
        if hybrid_split is None:
            raise ValueError("o custo do híbrido depende da repartição: passe `hybrid_split`")
        n_generations -= pareto_generations(n_generations, hybrid_split)
    return n_generations + 2


def generations_matching(algorithm: str, evaluations: int, pop_size: int) -> int:
    """As gerações com que o AG escalar ou o NSGA-II faz exatamente `evaluations`
    avaliações da população. Recusa um alvo que nenhum número inteiro de gerações
    alcança: um braço de mesmo custo que não iguala o custo não serve ao que se propõe."""
    per_generation = _POPULATIONS_PER_GENERATION[algorithm]
    populations, leftover = divmod(evaluations, pop_size)
    generations, remainder = divmod(populations - 1, per_generation)
    if leftover or remainder or generations < 1:
        raise ValueError(
            f"nenhum número inteiro de gerações dá {evaluations} avaliações ao "
            f"'{algorithm}' com população {pop_size}"
        )
    return generations


def arm_cost(run: dict) -> dict:
    """O custo de busca de um artefato do `multi_run`, por execução."""
    algorithm, pop_size, n_generations = run["algorithm"], run["pop_size"], run["n_generations"]
    split = run.get("hybrid_split")
    evaluations = population_evaluations(algorithm, pop_size, n_generations, split)
    best = best_reevaluations(algorithm, n_generations, split)
    gate_fired = [record.get("convergence_gate_fired", 0) for record in run["per_seed"]]
    confirmations = statistics.fmean(gate_fired)

    fights_population = evaluations * PAIRS * SIMS_PER_MATCHUP
    fights_best = best * PAIRS * SIMS_PER_MATCHUP
    fights_confirmations = confirmations * PAIRS * SIMS_CONVERGENCE_CHECK
    return {
        "algorithm": algorithm,
        "pop_size": pop_size,
        "n_generations": n_generations,
        "hybrid_split": split,
        "population_evaluations": evaluations,
        "best_reevaluations_max": best,
        "confirmations_mean": confirmations,
        "fights_population": fights_population,
        "fights_best_max": fights_best,
        "fights_confirmations_mean": fights_confirmations,
        "fights_total": fights_population + fights_best + fights_confirmations,
    }


def _arm_paths() -> List[Path]:
    return sorted(MULTI_RUN_DIR.glob("multi_run_*.json")) + sorted(CONTROLS_DIR.glob("multi_run_*.json"))


def _load(path: Path) -> dict:
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    refuse_if_stale(data.get("provenance"), f"{path.parent.name}/{path.name}",
                    allow_experiment_arm=True)
    return data


def cost_table() -> dict:
    arms = {path.stem.removeprefix("multi_run_"): arm_cost(_load(path)) for path in _arm_paths()}
    reference = arms[MULTI_RUN_GA_PATH.stem.removeprefix("multi_run_")]["fights_total"]
    for cost in arms.values():
        cost["relative_to_ga"] = cost["fights_total"] / reference
    return {
        "pairs": PAIRS,
        "sims_per_matchup": SIMS_PER_MATCHUP,
        "sims_convergence_check": SIMS_CONVERGENCE_CHECK,
        "arms": arms,
    }


def _print_table(table: dict) -> None:
    print(f"\n  Custo de busca por execução — {table['pairs']} pares × "
          f"{table['sims_per_matchup']} lutas por avaliação; confirmação com "
          f"{table['sims_convergence_check']} lutas por par\n")
    print(f"  {'braço':<24}{'gerações':>9}{'avaliações':>12}{'melhor ≤':>10}"
          f"{'confirm.':>10}{'lutas (M)':>11}{'× AG':>7}")
    print("  " + "-" * 81)
    for arm, cost in table["arms"].items():
        print(f"  {arm:<24}{cost['n_generations']:>9}{cost['population_evaluations']:>12,}"
              f"{cost['best_reevaluations_max']:>10}{cost['confirmations_mean']:>10.2f}"
              f"{cost['fights_total'] / 1e6:>11.2f}{cost['relative_to_ga']:>7.2f}")


def main() -> None:
    table = cost_table()
    _print_table(table)
    COST_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(COST_PATH, "w", encoding="utf-8") as fh:
        json.dump({"provenance": stamp(tool=__spec__.name), **table}, fh, indent=2,
                  ensure_ascii=False)
    print(f"\n  Salvo em {COST_PATH.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
