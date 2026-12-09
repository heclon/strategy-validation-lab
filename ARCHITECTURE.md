# Architecture

Planned design. `lab/market.py`, `lab/rules.py`, `lab/stats.py` and `db/migrations` exist today.

```
generator -> rule family -> backtest -> return streams -> bootstrap tests -> adjusted p values
                                                                  ^                |
                                              parallel workers (fixed seeds)    PostgreSQL -> API -> dashboard
```

- Every random draw comes from a seed that is stored, so any result can be replayed.
- Rules in one experiment share the same resampled bars, which keeps their correlation.
- Backend in Python with FastAPI, Pydantic and PostgreSQL. Dashboard in TypeScript with Vite and Playwright.
