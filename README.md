# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/tkwsnb/makefun-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/tkwsnb/makefun-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

## Design

Pure Python (standard library only) exact minimum vertex cover solver for graphs with up to 40 vertices:

- **Bitmask representation**: Each vertex adjacency list and closed-neighborhood complement is stored as a Python integer bitmask, with `bit_count()` and `bit_length()` used to compute induced degrees and iterate active vertices.
- **Component decomposition**: Isolated vertices contribute 0, and each connected component is solved independently via `size - alpha`, where `alpha` is the maximum independent set size.
- **Branch and bound**:
  - Initializes the lower bound for `alpha` with a greedy minimum-degree independent set.
  - Repeatedly reduces vertices of induced degree `<= 1` (selecting them and removing their closed neighborhood), resolves remaining degree-2 cycle components directly (`length // 2`), and prunes whenever `chosen + popcount(alive) <= best`.
  - Branches on a maximum-degree vertex by first including it (removing its closed neighborhood) and then excluding it.

## Run it

```bash
MAKEFUN_INPUT_DIR=/path/to/input MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

Reads the single `.in` file from `MAKEFUN_INPUT_DIR` (default `/input`) and writes the matching `.out` file to `MAKEFUN_OUTPUT_DIR` (default `/output`).

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
