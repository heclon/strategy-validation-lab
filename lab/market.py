"""Seeded market generator. Returns are in basis points."""

import random


def generate_returns(seed: int, count: int, edge: float = 0.0, memory: float = 0.0) -> list[float]:
    """Noise returns with an optional planted effect.

    `memory` adds lag one autocorrelation, which momentum rules can exploit.
    `edge` is a constant drift per bar. Both default to zero, the null market.
    """
    rng = random.Random(seed)
    out, prev = [], 0.0
    for _ in range(count):
        r = edge + memory * prev + rng.gauss(0, 10)
        out.append(r)
        prev = r
    return out
