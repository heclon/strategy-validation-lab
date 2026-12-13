# Architecture

Planned design. `lab/market.py`, `lab/rules.py`, `lab/stats.py` and `db/migrations` exist today.

```
generator, rule language -> computation graph -> evaluator -> return streams -> bootstrap tests -> adjusted p values
                                                                  ^                |
                                              parallel workers (fixed seeds)    SQLite -> API -> report page
```

- Every random draw comes from a seed that is stored, so any result can be replayed.
- Rules in one experiment share the same resampled bars, which keeps their correlation.
- Python with numpy. Hot loops work on flat arrays with no database calls. SQLite stores run records and results, so no database server is needed. FastAPI serves a small report page.
- Rules are written in a small language. The parser rejects any rule that reads a future bar.
- A fixed summation order keeps results identical for any number of workers.
- A slow and simple reference checks every number from the fast engine.
