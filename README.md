[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/durov001/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/durov001/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# SHORTEST PATH BLITZ — Dijkstra per source, early exit, least CPU time

An entry for the [make.fun competition "Shortest Path Blitz: Fastest Solver Wins"](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) (u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

`main.py` (Python 3.13, standard library only) reads one directed graph with
queries from `/input/<id>.in` and writes one exact shortest distance per
query (or `-1`) to `/output/<id>.out`. It groups queries by source, dedupes
identical pairs, and runs Dijkstra (`heapq`, exact integers) once per
distinct source, stopping as soon as that source's targets are settled.
Distance state is one reusable array reset only over touched nodes.
