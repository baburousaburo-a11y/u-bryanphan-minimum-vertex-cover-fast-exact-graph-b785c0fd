# u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/baburousaburo-a11y/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/baburousaburo-a11y/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/reward.svg)

Exact minimum vertex cover size for a batch of undirected graphs (N <= 40). Each connected component is solved separately: bipartite components by Koenig's theorem (maximum matching), the rest by a Tomita-style maximum-clique branch and bound on the complement graph over Python-int bitmasks, with a greedy clique-cover colouring bound and a min-degree greedy independent set as the initial lower bound. Answer = vertices - maximum independent set.

Run: `python3 main.py` — reads the single `/input/<id>.in`, writes `/output/<id>.out` (`MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR` override the dirs); with no input file it reads stdin and prints.
