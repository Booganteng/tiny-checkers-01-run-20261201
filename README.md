[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Booganteng/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Booganteng/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine

A 4 KB checkers engine in one file of standard-library Python.

`main.py` plays through the env at `MAKEFUN_ENV_URL`: alpha-beta search
with iterative deepening to a fixed node budget (20,000 nodes a move,
never a clock), a transposition table, capture-only quiescence, and an
evaluation of material (man 100, king 225), advancement and promotion
race, back-rank guard, centralisation and mobility. Deterministic: the
same position always gets the same move.
