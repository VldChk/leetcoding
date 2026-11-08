"""
Codeforces 2276A - Perfect Sandwiches  (Educational Round 195)  [rating 800]
https://codeforces.com/contest/2276/problem/A

All a slices of cheese and b slices of sausage must be used. Each sandwich
needs at least one slice of each and strictly more cheese than sausage. Find
the maximum number of sandwiches, or -1 if it is impossible.

Sample (a, b -> sandwiches):
  6 4 -> 2
  5 1 -> 1
  4 5 -> -1

Solution idea:
  Each sandwich uses at least one sausage slice, so there are at most b, and
  each has at least one more cheese than sausage, so there are at most a - b.
  If a <= b no distribution works, and otherwise min(b, a - b) is reachable.
  O(1).
"""
import sys


def solve(a: int, b: int) -> int:
    if a <= b:
        return -1
    else:
        return min(b, a-b)


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        a, b = (int(x) for x in next(it).split())
        out.append(str(solve(a, b)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2276/problem/A)
        assert solve(6, 4) == 2
        assert solve(5, 1) == 1
        assert solve(4, 5) == -1
        print("2276a.py: all tests passed")
