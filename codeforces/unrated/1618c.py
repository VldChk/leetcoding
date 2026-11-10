"""
Codeforces 1618C - Paint the Array  (Round 760, Div. 3)  [rating 1100]
https://codeforces.com/problemset/problem/1618/C

Choose a positive d, then paint each element of a red if d divides it and blue
otherwise. Print any d that makes every pair of neighbours differ in color, or
0 if none exists.

Sample (a -> one valid answer):
  [1, 2, 3, 4, 5]                -> 2
  [10, 5, 15]                    -> 0
  [100, 10, 200]                 -> 100
  [9, 8, 2, 6, 6, 2, 8, 6, 5, 4] -> 0
  [1, 3]                         -> 3

Solution idea:
  Colors must alternate, so d divides every element at even indices and none
  at odd indices, or the other way round. Any d that works for one side also
  divides that side's gcd, so the gcd can't divide anything on the other side
  either. Checking the two gcds is therefore enough. O(n log max(a)) time.
"""
import sys
from math import gcd


def solve(n: int, a: list[int]) -> int:
    if len(a) < 2:
        return a[0]

    gcd_even = 0

    for i in range(0, n, 2):
        gcd_even = gcd(gcd_even, a[i])

    gcd_odd = 0

    for i in range(1, n, 2):
        gcd_odd = gcd(gcd_odd, a[i])

    if gcd_even > 1 and gcd_odd > 1:
        if all(a[i] % gcd_odd != 0 for i in range(0, n, 2)):
            return gcd_odd
        if all(a[i] % gcd_even != 0 for i in range(1, n, 2)):
            return gcd_even
        return 0
    elif gcd_even > 1:
        return gcd_even if all(a[i] % gcd_even != 0 for i in range(1, n, 2)) else 0
    elif gcd_odd > 1:
        return gcd_odd if all(a[i] % gcd_odd != 0 for i in range(0, n, 2)) else 0
    return 0


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        a = [int(x) for x in next(it).split()]
        out.append(str(solve(n, a)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/problemset/problem/1618/C)
        # Any working d is accepted, so check the coloring itself.
        for a, possible in (([1, 2, 3, 4, 5], True), ([10, 5, 15], False), ([100, 10, 200], True),
                            ([9, 8, 2, 6, 6, 2, 8, 6, 5, 4], False), ([1, 3], True)):
            d = solve(len(a), a)
            if possible:
                red = [x % d == 0 for x in a]
                assert all(p != q for p, q in zip(red, red[1:]))
            else:
                assert d == 0
        print("1618c.py: all tests passed")
