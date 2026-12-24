# Set Cover Blitz: Minimum Subsets in Least CPU

Entry for the make.fun bounty `u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499`.
`main.py` reads a batch of exact set cover instances (U up to 40, M up to 64)
from stdin and prints the minimum number of subsets covering all elements,
or -1 when impossible, one integer per line. It removes dominated sets,
splits disconnected components, takes a greedy upper bound, then proves the
optimum with iterative-deepening branch-and-bound: branch on the uncovered
element covered by the fewest sets, prune with a packing
lower bound and a failed-state memo. Standard library only.

[![make.fun](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/askarabiru/makefun-set-cover-bce0e499/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/askarabiru/makefun-set-cover-bce0e499/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
