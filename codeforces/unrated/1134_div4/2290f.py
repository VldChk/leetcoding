"""
Codeforces 2290F - Value Counters  (Round 1134, Div. 4, virtual)
https://codeforces.com/contest/2290/problem/F

For a permutation p, start with b = all zeros and, for every pair of values
x < y where x stands left of y, subtract 1 from b[x] and add 1 to b[y].
Given b, print p, or -1 if no permutation produces it. n <= 2*10^5.

Samples (b -> p):
  [0, -1, 1]     -> 2 3 1
  [0]            -> 1
  [1, 1]         -> -1
  [-2, 1, -1, 2] -> 3 1 4 2
  [-1, 0, 1]     -> -1

Upsolve: accepted in practice four days after the virtual.

Solution idea:
  If value v stands at position q, then b[v] = q + v - n - 1, so each position
  follows directly: q = n + 1 + b[v] - v. Reject a non-zero total, positions
  out of range and collisions. The zero total also rules out position 0.
  O(n) time and space.
"""
import sys
from typing import Union


def solve(n: int, a: list[int]) -> list[Union[int, None]]:

    if sum(a) != 0:
        return [-1]

    res: list[Union[int, None]] = [None] * (n+1)

    for i, x in enumerate(a, start=1):
        idx = n + 1 + x - i
        if idx < 0 or idx > n or res[idx] is not None:
            return [-1]
        res[idx] = i

    return res[1:]


def main(data: str) -> None:
    it = iter(data.split())
    for _ in range(int(next(it))):
        n = int(next(it))
        print(*solve(n, [int(next(it)) for _ in range(n)]))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        for b, want in (([0, -1, 1], [2, 3, 1]), ([0], [1]), ([1, 1], [-1]),
                        ([-2, 1, -1, 2], [3, 1, 4, 2]), ([-1, 0, 1], [-1])):
            assert solve(len(b), b) == want
        print("2290f.py: all tests passed")
