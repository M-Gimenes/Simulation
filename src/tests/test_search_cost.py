"""
Smoke test do modelo de custo: a contabilidade de `search_cost` contra os laços reais.

O custo é derivado da estrutura de `ga.run`, `nsga2.run` e `hybrid.run`. Uma mudança
nesses laços — reavaliar a população inicial duas vezes, deixar de reavaliar os pais —
tornaria falsa a tabela de custo e o número de gerações dos braços de mesmo custo, sem
erro nenhum. O teste roda cada algoritmo com orçamento mínimo e conta os elencos que de
fato passaram pelo round-robin, separando avaliações da população, reavaliações do melhor
e confirmações de convergência pelo caminho por onde cada uma passa.

Tudo roda sob `if __name__ == "__main__"`, como nos outros testes que avaliam elencos.

Rode com: py -m src.tests.test_search_cost
"""

from collections import Counter

import src.engine.fitness as fitness
import src.engine.ga as ga
import src.engine.nsga2 as nsga2
from src.engine import hybrid
from src.experiments.equal_cost import ARMS, matched_budget
from src.experiments.search_cost import (
    best_reevaluations,
    generations_matching,
    population_evaluations,
)

POP = 8
GENS = 4
SIMS_EVAL = 4      # lutas por par de uma avaliação no teste
SIMS_CONFIRM = 5   # distinto de SIMS_EVAL: é por ele que a confirmação se separa


def separator(title: str) -> None:
    print(f"\n{'─'*60}")
    print(f"  {title}")
    print('─'*60)


class _Counting:
    """Conta os round-robins por número de lutas e as reavaliações do melhor em `ga.run`."""

    def __init__(self):
        self.round_robins = Counter()
        self.best = 0
        self._round_robin = fitness._run_round_robin
        self._evaluate_detail = ga.evaluate_detail

    def __enter__(self):
        def round_robin(chars, sims, seed_base):
            self.round_robins[sims] += 1
            return self._round_robin(chars, sims, seed_base)

        def evaluate_detail(individual):
            self.best += 1
            return self._evaluate_detail(individual)

        fitness._run_round_robin = round_robin
        ga.evaluate_detail = evaluate_detail
        return self

    def __exit__(self, *exc):
        fitness._run_round_robin = self._round_robin
        ga.evaluate_detail = self._evaluate_detail

    @property
    def population(self) -> int:
        return self.round_robins[SIMS_EVAL] - self.best


def _check(label, counted, result, algorithm, split=None):
    expected = population_evaluations(algorithm, POP, GENS, split)
    assert counted.population == expected, (
        f"{label}: {counted.population} avaliações da população, o modelo diz {expected}"
    )
    ceiling = best_reevaluations(algorithm, GENS, split)
    assert counted.best <= ceiling, (
        f"{label}: {counted.best} reavaliações do melhor, acima do teto {ceiling}"
    )
    fired = getattr(result, "convergence_gate_fired", 0)
    assert counted.round_robins[SIMS_CONFIRM] == fired, (
        f"{label}: {counted.round_robins[SIMS_CONFIRM]} confirmações, o gate disparou {fired}"
    )
    print(f"  ✓ {label}: {expected} avaliações da população, {counted.best} ≤ {ceiling} "
          f"reavaliações do melhor, {fired} confirmações")


def test_model_matches_the_loops():
    separator("modelo de custo: as avaliações contadas batem com as previstas")
    for seed in (3, 11):
        with _Counting() as counted:
            result = ga.run(seed=seed, verbose=False, pop_size=POP, n_generations=GENS)
        _check(f"AG escalar (seed {seed})", counted, result, "ga")

        with _Counting() as counted:
            result = nsga2.run(seed=seed, verbose=False, pop_size=POP, n_generations=GENS)
        _check(f"NSGA-II (seed {seed})", counted, result, "nsga2")

        for split in (0.25, 0.5):
            with _Counting() as counted:
                result = hybrid.run(seed=seed, verbose=False, pop_size=POP,
                                    n_generations=GENS, split=split)
            _check(f"híbrido split {split} (seed {seed})", counted, result, "hybrid", split)

    # Com orçamento mínimo o gate não dispara sozinho, e a contagem de confirmações
    # ficaria testada só no zero. Forçado a disparar, ele confirma uma vez e para.
    balanced = ga.roster_balanced
    ga.roster_balanced = lambda detail: True
    try:
        with _Counting() as counted:
            result = ga.run(seed=3, verbose=False, pop_size=POP, n_generations=GENS)
    finally:
        ga.roster_balanced = balanced
    assert result.convergence_gate_fired == 1
    _check("AG escalar com o gate forçado", counted, result, "ga")


def test_generations_matching_inverts_the_model():
    separator("generations_matching: o inverso exato do modelo")
    for algorithm in ("ga", "nsga2"):
        for generations in (1, 75, 150, 226):
            evaluations = population_evaluations(algorithm, 300, generations)
            assert generations_matching(algorithm, evaluations, 300) == generations
    print("  ✓ AG escalar e NSGA-II recuperam as gerações a partir das avaliações")

    for algorithm, evaluations in (("ga", 301), ("nsga2", 300 * 152)):
        try:
            generations_matching(algorithm, evaluations, 300)
        except ValueError:
            continue
        raise AssertionError(f"{algorithm}: {evaluations} avaliações não têm gerações inteiras")
    print("  ✓ recusa um alvo que nenhum número inteiro de gerações alcança")


def test_equal_cost_arms_match_their_reference():
    separator("equal_cost: cada braço iguala as avaliações do braço de referência")
    for arm, (algorithm, reference) in ARMS.items():
        budget = matched_budget(arm)
        matched = budget["matched_cost"]
        own = population_evaluations(algorithm, 300, budget["n_generations"])
        assert own == matched["population_evaluations"], (
            f"{arm}: {own} avaliações contra {matched['population_evaluations']} de '{reference}'"
        )
        print(f"  ✓ {algorithm} com {budget['n_generations']} gerações = {own:,} avaliações "
              f"= '{reference}' com {matched['reference_generations']}")


if __name__ == "__main__":
    originals = {
        (fitness, "SIMS_PER_MATCHUP"): fitness.SIMS_PER_MATCHUP,
        (fitness, "N_WORKERS"): fitness.N_WORKERS,
        (nsga2, "N_WORKERS"): nsga2.N_WORKERS,
        (ga, "SIMS_CONVERGENCE_CHECK"): ga.SIMS_CONVERGENCE_CHECK,
    }
    # Serial, para que toda avaliação passe pelo round-robin deste processo, onde é contada.
    fitness.SIMS_PER_MATCHUP = SIMS_EVAL
    fitness.N_WORKERS = 1
    nsga2.N_WORKERS = 1
    ga.SIMS_CONVERGENCE_CHECK = SIMS_CONFIRM
    try:
        test_model_matches_the_loops()
    finally:
        for (module, name), value in originals.items():
            setattr(module, name, value)
    test_generations_matching_inverts_the_model()
    test_equal_cost_arms_match_their_reference()
    print("\n  Todos os testes passaram.")
