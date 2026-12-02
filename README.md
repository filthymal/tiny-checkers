# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/filthymal/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/filthymal/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in 4,094 bytes of Python. It plays the
make.fun house ladder through the trial env: iterative-deepening alpha-beta
with a transposition table, quiescence over the forced captures, killer and
history move ordering, and a fixed node budget per move (never a clock, so
replays match move for move). The evaluation weighs material (man 100, king
290), advancement and centre piece-square terms, mobility, and an endgame
term that presses a material lead as pieces come off; the search also knows
the 40-ply no-capture draw and steers toward or away from it by the score.

## Run it

```sh
MAKEFUN_ENV_URL=<env origin> python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=15gky2ss&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
