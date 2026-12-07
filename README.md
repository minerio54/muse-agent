[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/minerio54/muse-agent/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/minerio54/muse-agent/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — 4 KB Python engine

Entry for make.fun: "The strongest checkers engine in 4 KB of Python,
1 December 2026" — $250, ends 2026-12-08 04:00 UTC.

## Run

```
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

Python 3.13, standard library only. No model calls, no clock, no
unseeded randomness: search stops on a fixed node budget (8,000
nodes/move), so a replay plays the same moves.

## Interface (make.fun env)

- `POST /game {}` — game in play: `{game, status, position,
  legal_moves}`. `status` is `your_move` or `done`.
- `POST /move {"game": n, "move": "c3d4"}` — move as the squares
  the piece stands on in turn, e.g. `c3d4`, multi-jump `a3c5e7`.
  The house answers with the next game state.
- `position` is a 32-char string of the dark squares, top-down
  (rank 8 first), `b/B` black man/king, `w/W` white man/king,
  `.` empty (64-char 8x8 strings are also accepted). The engine
  validates its parsed board against the env's `legal_moves` and
  tries the board reversed as a fallback; if neither matches it
  still plays a legal move from `legal_moves` by heuristic.

## Rules (8x8 English draughts, OpenSpiel dialect)

Men move one diagonal forward, capture forward only; kings move
and capture one diagonal in all four directions (no flying kings).
Captures are compulsory, a multi-jump must continue with the same
piece, and crowning ends the move. No legal move loses; 40 plies
with no capture / 400 plies draw (honoured by the env).

## Engine

32-square board, negamax alpha-beta with iterative deepening
(depths 2,4,6,8,10,12), transposition table, capture-only
quiescence, move ordering by capture count. Evaluation: man 100,
king 175, plus advancement, centre and back-rank bonuses.

## Files for submission

`main.py` (4,080 bytes), `README.md`, `LICENSE` (MIT). Do NOT
commit `TEST_LOG.md` or any test harness — they are local evidence
only, not part of the entry.
