# Strategy Validation Lab

When you test thousands of trading rules on the same market, the best one looks good by luck alone. This project builds the statistical engine that tells luck from a real edge, and a test bench that proves it works. All markets are generated and nothing here is financial advice.

**Status: early scaffold.** A market generator, one rule family, a naive test, a first reality check and the first database tables exist.

## The hard part

Rules built on the same market are correlated, so ordinary corrections do not fit. The engine implements a bootstrap reality check and a stepwise false discovery control for correlated rules (Romano and Wolf style), and is checked against markets where the truth is known.

## Milestones

| # | Milestone | Hours (estimate) |
|---|---|---|
| 1 | Market generator with planted effects, CSV import and export | 3 |
| 2 | Rule families, backtest engine with costs, and an independent slow reference | 4 |
| 3 | Bootstrap reality check for correlated rules | 5 |
| 4 | Stepwise false discovery control | 5 |
| 5 | False positive and power study, run in parallel with reproducible results | 4 |
| 6 | Result store and API | 3 |
| 7 | Dashboard and browser tests | 4 |

## Done when

- Over 2,000 markets with no edge and 500 rules each, the chance of calling any rule real stays within 1 point of the chosen level.
- On markets with a planted effect, the engine finds it at the stated power, and untested rules stay unflagged.
- Naive best rule testing shows a false positive rate far above the level on the same markets.
- The engine matches the slow reference on 1,000 runs, and changing future bars never changes a past decision.
- One worker and four workers give identical results.

## Run

```
python3 -m unittest
```
