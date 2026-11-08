"""
Codeforces 2275A - In Search of Convenience  (Round 1125, Div. 3)  [rating 800]
https://codeforces.com/contest/2275/problem/A

A router stands at lattice point (x0, y0) and reaches exactly R metres.
Find any lattice point at distance exactly R from it. x0 and y0 are in
[-10, 10] and R is in [1, 25].

Sample (x0, y0, R -> one valid point; any valid point is accepted):
  0 0 1    -> 0 1
  5 5 5    -> 2 1
  10 10 13 -> -2 5

Solution idea:
  pairs() looks for integer offsets (a, b) with a^2 + b^2 = R^2, trying
  a = 0 first. R^2 is a perfect square, so a = 0, b = R always works: the
  search stops at once and the answer is (x0, y0 - R). O(1) per test case.
"""
import sys
from math import isqrt


def pairs(c2):
    c = isqrt(c2)
    assert c * c == c2

    for a in range(isqrt(c2 // 2) + 1):
        b2 = c2 - a * a
        b = isqrt(b2)

        if b * b == b2:
            return (a, b)

    return (0, isqrt(c2))


def solve(a:int, b:int, r:int) -> tuple[int, int]:
    dist_a, dist_b = pairs(r * r)

    return (a - dist_a, b - dist_b)


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        a, b, r = (int(x) for x in next(it).split())
        out.append(" ".join(map(str, solve(a, b, r))))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2275/problem/A)
        # Any point at distance R is accepted, so check the distance itself.
        for x0, y0, r in ((0, 0, 1), (5, 5, 5), (10, 10, 13)):
            x, y = solve(x0, y0, r)
            assert (x - x0) ** 2 + (y - y0) ** 2 == r * r
        print("2275a.py: all tests passed")
