# tiny-checkers

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kampungamanah/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kampungamanah/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 3,944 bytes of Python for [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201) — the strongest checkers engine in 4 KB of Python.

`main.py` is the whole engine (standard library only). It plays the env's games with a bitboard alpha-beta search: iterative deepening to a fixed node budget, a transposition table shared across the whole trial, capture-first move ordering, quiescence through forced captures, and a material + piece-square evaluation with an endgame scale. Deterministic: no clock, no unseeded randomness, so a replay reproduces every move.

## How it plays

- Bitboard move generation for English draughts: compulsory captures, multi-jumps, crowning ends the move.
- Negamax alpha-beta with a transposition table shared across the whole trial.
- Fixed node budget per move by piece count (5,000 / 10,000 / 20,000), so the whole trial stays inside the 360 s clock.
- Draw-aware: a position 40 plies past the last capture scores as a draw.
