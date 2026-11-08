"""
Codeforces 2283A - Numbers on the Board  (Educational Round 196)
https://codeforces.com/contest/2283/problem/A

All integers from l to r are on the board. A number is beautiful if it equals
the sum of all numbers on the board, including itself. Erase as few numbers as
possible so that at least one beautiful number remains.

Sample (l, r -> erased):
  0 0   -> 0
  2 6   -> 4
  -5 -3 -> 2
  -2 2  -> 0
  -2 3  -> 0
  -2 5  -> 2
  -6 2  -> 3
  0 4   -> 3

Solution idea:
  A number is beautiful exactly when the others sum to 0. If every number has
  the same sign, the others can only sum to 0 by not existing, so keep one
  number and erase r - l. Otherwise pair each x with -x across the two sides.
  If |l| == r the whole board sums to 0, and 0 itself is beautiful. If not, the
  longer side has d = | |l| - r | unpaired numbers: keep one as the beautiful
  number and erase the other d - 1. O(1).
"""
import sys


def solve(a: int, b: int) -> int:
    if a > 0:
        return b-a

    if b < 0:
        return abs(a) - abs(b)

    if abs(a) == b:
        return 0

    return abs(abs(a) - b) - 1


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
        # Official samples (codeforces.com/contest/2283/problem/A)
        assert solve(0, 0) == 0
        assert solve(2, 6) == 4
        assert solve(-5, -3) == 2
        assert solve(-2, 2) == 0
        assert solve(-2, 3) == 0
        assert solve(-2, 5) == 2
        assert solve(-6, 2) == 3
        assert solve(0, 4) == 3
        print("2283a.py: all tests passed")
