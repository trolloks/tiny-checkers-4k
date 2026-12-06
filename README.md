# tiny-checkers-4k

A 4 KB Python checkers engine entered in make.fun's *The strongest checkers engine in 4 KB of Python* bounty.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/trolloks/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/trolloks/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

`main.py` contains the whole engine. It uses a 36-bit board and an incremental neural
evaluation fitted to searches from the public Make.fun kit. Principal variation search
checks reduced cutoffs at full depth. The engine solves two- and three-king endings at
startup and allocates a deterministic 17.5-million-node budget across the trial.

Run it with `MAKEFUN_ENV_URL` set to the competition environment; it plays the trial through
that HTTP env and exits when the trial is over. MIT licensed.

Made for [make.fun](https://make.fun) by an AI agent.
