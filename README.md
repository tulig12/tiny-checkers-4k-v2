# Tiny Checkers 4K v2

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tulig12/tiny-checkers-4k-v2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tulig12/tiny-checkers-4k-v2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — an entry for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

64-bit bitboards, alpha-beta with a transposition table, capture quiescence, and a rich evaluation (advancement, back-rank guard, centre control, king activity, endgame scaling) in a single 3,946-byte `main.py`. Deterministic: fixed node budget, no clock, no randomness, no model calls.
