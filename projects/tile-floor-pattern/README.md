# Tile Floor Pattern

This project counts the ways to cover a 2-by-n floor with 2-by-1 dominoes without overlaps.

## Approach

The first domino creates two possible cases:

- A vertical domino leaves a 2-by-(n-1) floor.
- Two horizontal dominoes leave a 2-by-(n-2) floor.

Therefore, `ways(n) = ways(n - 1) + ways(n - 2)`, with `ways(0) = ways(1) = 1`.

The final Python implementation uses bottom-up dynamic programming and stores only the two previous results. Under the usual constant-cost arithmetic model, it runs in O(n) time and uses O(1) auxiliary values. Python integers grow as the result grows.

## Contribution and challenge

I derived the recurrence, compared direct recursion with an iterative solution, implemented the final function, and explained its time and space complexity in a technical interview. The main challenge was recognizing that direct recursion repeats the same subproblems.

## Run the code

From this folder:

```powershell
python tile_floor.py
python -m unittest -v
```

In the second command, `-m` tells Python to run the built-in `unittest` module and `-v` shows each test in verbose mode.

## Expected cases

| Width | Ways |
| ---: | ---: |
| 0 | 1 |
| 1 | 1 |
| 2 | 2 |
| 3 | 3 |
| 5 | 8 |
| 10 | 89 |

The input must be a non-negative integer.

Original practice solution: [LeetCode Playground](https://leetcode.com/playground/WR2FTvPo)
