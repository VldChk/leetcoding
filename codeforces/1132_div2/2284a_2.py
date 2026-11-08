"""
Codeforces 2284A2 - 15K4JR3B (Hard Version)  (Round 1132, Div. 2)
https://codeforces.com/contest/2284/problem/A2

Points A, B and C start at the origin. The i-th of exactly n operations moves
one point by exactly 2^{a_i} along one axis. Find the maximum doubled area of
triangle ABC.

Sample (a -> answer):
  [0 0]            -> 1
  [0 0 1]          -> 4
  [0 1 2 2 4 0]    -> 192
  [24 24 24 0 0 0] -> 562950054084608

Solution idea:
  The same right-triangle shape applies, so the answer is x * y, where x and y
  are the sums of two groups of the powers of two. The product is largest when
  the sums are as close as possible. Taking the powers from largest to smallest
  and adding each to the smaller leg achieves that, because each power divides
  every power placed before it. O(n log n) for the sort.
"""
import sys


def solve(a: list[int]) -> int:
    a.sort(reverse=True)
    x = 0
    y = 0
    for i in a:
        curr = 2**i
        if x < y:
            x += curr
        else:
            y += curr
    return x*y


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        a = [int(x) for x in next(it).split()]
        out.append(str(solve(a)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2284/problem/A2)
        assert solve([0, 0]) == 1
        assert solve([0, 0, 1]) == 4
        assert solve([0, 1, 2, 2, 4, 0]) == 192
        assert solve([24, 24, 24, 0, 0, 0]) == 562950054084608
        print("2284a_2.py: all tests passed")
