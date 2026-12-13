# Strategy Validation Lab

When you test thousands of trading rules on the same market, the best one looks good by luck alone. This project builds the statistical engine that tells luck from a real edge, and a test bench that proves it works. All markets are generated and nothing here is financial advice.

**Status: early scaffold.** A market generator, one rule family, a naive test, a first reality check and the first database tables exist.

## The hard part

Rules built on the same market are correlated, so ordinary corrections do not fit. The engine implements a bootstrap reality check and a stepwise false discovery control for correlated rules (Romano and Wolf style), and is checked against markets where the truth is known.

## Planned scale

1,000 rules over 100 assets and 10 years of daily bars, about 252 million rule and bar evaluations. A small rule language (rolling means, volatility, ranks, crossovers, thresholds) is parsed and checked so that no rule can read a future bar, then compiled into one computation graph so shared pieces are computed once. Markets are generated with fat tails and volatility clustering. Signals use data up to one bar close and fill at the next close, with fixed costs and slippage in basis points and no order book. Run records and results are stored in SQLite.

## Milestones

| # | Milestone | Hours (estimate) |
|---|---|---|
| 1 | Seeded market generator with planted effects | 2 |
| 2 | Rule language with parser and checks, costs and the slow reference | 4 |
| 3 | Computation graph and fast evaluator | 5 |
| 4 | Numeric accuracy checks against the reference | 3 |
| 5 | Parallel runs with identical results | 3 |
| 6 | Bootstrap reality check | 4 |
| 7 | Stepwise false discovery control and the error and power study | 5 |
| 8 | Benchmarks, result store and a small report page | 2 |

## Done when

- A full run with 1,000 bootstrap resamples finishes in under 10 minutes on 4 cores.
- The fast engine matches the reference within a relative error of 1e-9 on 1,000 generated cases.
- One worker and four workers give identical results.
- Over 2,000 smaller markets with no edge, the chance of calling any rule real stays within 1 point of the chosen level.
- On markets with a planted effect, the engine finds it at a power stated in advance.
- Changing future bars never changes a past decision.

## Run

```
python3 -m unittest
```
