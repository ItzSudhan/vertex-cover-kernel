# vertex-cover-kernel

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ItzSudhan/vertex-cover-kernel/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ItzSudhan/vertex-cover-kernel/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

An exact minimum vertex cover solver for batches of graphs of up to 40 vertices, in pure Python 3.13 with the standard library only. The cover size is N minus a maximum independent set. At the root, vertices with at most one neighbour are peeled off, the graph is split into connected parts, and cliques and cycles are answered directly; each remaining part is solved by a lean bitmask branch and bound in which a greedy clique cover bounds each branch, the search branches in colour order and a greedy independent set seeds the best size. Every bit walk goes from the highest bit down with bit_length and table lookups, so the hot loops build no temporary integers, and sparse parts are renumbered by descending degree first. Tested against an independent memoised solver on random, regular, dense, bipartite, tree, symmetric, planted and trap graphs. It reads the batch from `/input/<id>.in` and writes one answer per graph to `/output/<id>.out`.

## Run it

```sh
MAKEFUN_INPUT_DIR=./examples MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=1pww8frk&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
