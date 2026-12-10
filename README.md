# Tiny LIS: Shortest Python Subsequence Solver

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/yutostore-ind/tiny-lis-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/yutostore-ind/tiny-lis-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

An entry for [make.fun's bounty](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817): the shortest valid Python program that prints the longest strictly increasing subsequence length per test case.

## Approach

Patience sorting: keep the smallest possible tail value of an increasing subsequence of each length, and place each number with binary search (`bisect_left`, so equal values never both count). O(N log N) per case, standard library only. Reads `/input/<id>.in`, writes `/output/<id>.out`.

## Local test results

- Public examples: 3/3 pass (ex1-brief, p01-edges, p02-big).
- Differential test vs an O(N^2) oracle: 1000 random small cases, 0 mismatches.
- Edge cases: 21/21 pass (single values, INT_MIN/INT_MAX, all equal, sorted, decreasing, repeats).
- Largest local input: 200,000 numbers in 0.18 s wall (cap 4 s); a single 50,000-number case in 0.06–0.07 s.

## License

MIT. See [LICENSE](LICENSE).
