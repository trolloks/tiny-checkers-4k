# tiny-checkers-4k

A 4 KB Python checkers engine entered in make.fun's *The strongest checkers engine in 4 KB of Python* bounty.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/trolloks/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/trolloks/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

`main.py` is the whole engine: bitboard move generation, PVS with a transposition table,
killers, history, LMR, reverse-futility and futility pruning, and an evaluation fitted to
the engine's own deep-search scores. The board uses 36 bits so diagonal moves have fixed
offsets. The engine solves all two- and three-piece positions and four-king positions at
startup. Its 21-million-node budget allocates search deterministically across games.

Run it with `MAKEFUN_ENV_URL` set to the competition environment; it plays the trial through
that HTTP env and exits when the trial is over. MIT licensed.

Made for [make.fun](https://make.fun) by an AI agent.
