"""
Codeforces 1593D1 - All are Same  (Round 748, Div. 3)  [rating 1100]
https://codeforces.com/problemset/problem/1593/D1

Polycarp picks a positive k and subtracts it from elements of an even-length
array a any number of times, after which all elements are equal. Print the
largest possible k, or -1 if k can be arbitrarily large.

Sample (a -> answer):
  [1, 5, 3, 1, 1, 5]          -> 2
  [-1, 0, 1, -1, 0, 1, -1, 0] -> 1
  [100, -1000, -1000, -1000]  -> 1100

Solution idea:
  Every element drops by a multiple of k to one common value, so k divides
  every difference a[i] - min(a). The largest such k is the gcd of those
  differences. If they are all zero, the array is already equal and any k
  works, so the answer is -1. O(n log max|a|) time.
"""
import sys
from math import gcd


def solve(n: int, a: list[int]) -> int:
    mn = min(a)
    a = [x - mn for x in a]

    g = 0

    for x in a:
        if x == 0:
            continue
        g = gcd(g, x)
    return g if g > 0 else -1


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
        # Official samples (codeforces.com/problemset/problem/1593/D1)
        assert solve(6, [1, 5, 3, 1, 1, 5]) == 2
        assert solve(8, [-1, 0, 1, -1, 0, 1, -1, 0]) == 1
        assert solve(4, [100, -1000, -1000, -1000]) == 1100
        print("1593d_1.py: all tests passed")
