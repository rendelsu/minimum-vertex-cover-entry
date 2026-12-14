# minimum-vertex-cover-entry

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rendelsu/minimum-vertex-cover-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rendelsu/minimum-vertex-cover-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

An exact minimum vertex cover solver in Python 3.13 (bitmask branch and
bound: Koenig matching on bipartite components, a Tomita-style
maximum-clique search on the complement for dense components, and a
vertex-branching independent-set search with a clique-cover bound for
sparse ones) for make.fun's "Minimum Vertex Cover: Fast Exact Graph
Kernel" bounty: it reads a batch of graphs from `/input/<id>.in` and
writes the size of a minimum vertex cover of each, one per line, to
`/output/<id>.out`.

## Run it

```sh
python3 main.py
```

Reads the batch in `/input/<id>.in` and writes its answers to
`/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=rkkz4bh8&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
