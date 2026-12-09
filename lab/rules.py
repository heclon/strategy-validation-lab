"""A family of mechanical entry rules and their return streams."""


def momentum_rule_returns(returns: list[float], lookback: int, cost: float = 0.0) -> list[float]:
    """Long if the last `lookback` returns sum above zero, else short.

    The position for bar t uses only bars before t, so the rule cannot see the future.
    `cost` is charged in basis points whenever the position flips.
    """
    out, prev_pos = [], 0
    for t in range(len(returns)):
        window = returns[max(0, t - lookback):t]
        pos = 1 if sum(window) > 0 else -1
        out.append(pos * returns[t] - (cost if pos != prev_pos and t > 0 else 0.0))
        prev_pos = pos
    return out


def rule_family(returns: list[float], lookbacks: range, cost: float = 0.0) -> list[list[float]]:
    return [momentum_rule_returns(returns, lb, cost) for lb in lookbacks]
