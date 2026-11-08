"""
Codeforces 2275C - Unrequited Love  (Round 1125, Div. 3)  [rating 1000]
https://codeforces.com/contest/2275/problem/C

A synthesizer has n keys worth a_1..a_n. A triad starting at x
(1 <= x <= n - 4) presses keys x, x + 2 and x + 4, and is worth
a_x + a_{x+2} - a_{x+4}. Count the unordered pairs of different triads
that share no key and have equal worth.

Sample (a -> pairs):
  [5 1 4 2 2 -4]                     -> 1
  [0 0 0 0 0 0 0]                    -> 2
  [-4 3 0 -4 -4 -1 -4 1 -3 -2 -2 -1] -> 5

Solution idea:
  Group the triads by worth in a dict and count C(c, 2) pairs for each group
  of size c. Two triads share a key only when their starts differ by exactly
  2 or 4, so during the scan each triad also counts the earlier equal-worth
  triads at those two distances, and those pairs are subtracted at the end.
  O(n) expected time and space.
"""
import math
import sys


def solve(n:int, a_list:list[int]) -> int:
    d = {}
    i = 0
    overlaps = 0
    while i < n-4:
        t = a_list[i] + a_list[i+2] - a_list[i+4]
        if t in d:
            d[t] += 1
        else:
            d[t] = 1

        if i >= 2:
            overlaps += (a_list[i-2] + a_list[i] - a_list[i+2] == t)

        if i >= 4:
            overlaps += (a_list[i-4] + a_list[i-2] - a_list[i] == t)

        i += 1

    res = 0

    for values in d.values():
        if values >= 2:
            res += math.comb(values, 2)

    return res - overlaps


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        a_list = [int(x) for x in next(it).split()]
        out.append(str(solve(n, a_list)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2275/problem/C)
        assert solve(6, [5, 1, 4, 2, 2, -4]) == 1
        assert solve(7, [0, 0, 0, 0, 0, 0, 0]) == 2
        assert solve(12, [-4, 3, 0, -4, -4, -1, -4, 1, -3, -2, -2, -1]) == 5
        print("2275c.py: all tests passed")
