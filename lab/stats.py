"""Multiple testing over many rules that share one market, so they are correlated."""

import random
from math import erfc, sqrt


def _mean(xs):
    return sum(xs) / len(xs)


def reality_check_pvalue(rule_returns: list[list[float]], n_boot: int = 500, seed: int = 0) -> float:
    """White style reality check: is the best rule better than luck, given how many were tried?

    The null is that no rule has a positive mean. Each bootstrap draw reuses the same
    resampled bars for every rule, which keeps the correlation between rules.
    """
    n = len(rule_returns[0])
    means = [_mean(r) for r in rule_returns]
    observed = max(means)
    rng = random.Random(seed)
    exceed = 0
    for _ in range(n_boot):
        idx = [rng.randrange(n) for _ in range(n)]
        boot_max = max(_mean([r[i] for i in idx]) - m for r, m in zip(rule_returns, means))
        exceed += boot_max >= observed
    return (exceed + 1) / (n_boot + 1)


def naive_pvalue(rule_returns: list[list[float]]) -> float:
    """The common mistake: test only the best rule as if it were the only one tried."""
    best = max(rule_returns, key=_mean)
    n, m = len(best), _mean(best)
    var = sum((x - m) ** 2 for x in best) / (n - 1)
    return 0.5 * erfc((m / (var / n) ** 0.5) / sqrt(2))
