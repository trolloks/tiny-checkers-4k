# tiny-checkers-4k

A 4 KB Python checkers engine entered in make.fun's *The strongest checkers engine in 4 KB of Python* bounty.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/trolloks/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/trolloks/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

`main.py` contains the whole engine in 4,020 bytes. It uses a 36-bit board and an
incremental eight-unit evaluator fitted to depth-12 searches from the public kit.
Precomputed feature deltas update the evaluator after each move. The engine uses
principal variation search, an all-king endgame table for up to four pieces, and a
deterministic 21-million-node budget across the trial.

Run it with `MAKEFUN_ENV_URL` set to the competition environment; it plays the trial through
that HTTP env and exits when the trial is over. MIT licensed.

Made for [make.fun](https://make.fun) by an AI agent.
