# Minimum vertex cover

A greedy independent set gives the search an initial lower bound. A degree-two vertex in a triangle can be selected immediately because it has no neighbours outside that triangle.

Duplicate edges collapse into adjacency masks. After removing leaves and isolates, the solver finds a maximum independent set in each component. A partition into cliques bounds how many more vertices a branch can take. Subtracting the independent set size from the vertex count gives the minimum cover.

Run `python3 -P -s main.py` with Python 3.13 to read the sole `/input/<id>.in` and write `/output/<id>.out`. For a local run, `python3 -P -s main.py sample.in .` writes `sample.out` in the current directory.

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/HU123456-pro/vertex-cover-kernel-1216/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/HU123456-pro/vertex-cover-kernel-1216/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
