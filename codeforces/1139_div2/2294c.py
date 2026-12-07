"""
Codeforces 2294C - Double Split Experiment  (Round 1139, Div. 2)
https://codeforces.com/contest/2294/problem/C

Count the ways to cut the array into three non-empty contiguous parts so that
(sum of first) * (sum of third) = (sum of second).
3 <= n <= 2*10^5, |a[i]| <= 10^4.

Samples (a -> answer):
  [2, 6, 3]                -> 1      [2, 1, 5, 1, 2]      -> 2
  [-2, 2, 0, 4, -2, -2]    -> 2      [-1, 3, -3, 2, -2]   -> 4
  [3, 1, 4, 2]             -> 0      [-1, 1, -1]          -> 1
  [-1, 1, 2, 6, 3, 1, -1]  -> 1

Solution idea:
  Fix the first part, with sum A, and let T be the sum of what remains. With C
  the third part's sum, A*C = T - C, so C * (A+1) = T: at most one C works,
  and a Counter of suffix sums says how often it occurs. If A = -1, T must be
  0 and then every cut works. O(n) time and space.
"""
import sys


from itertools import accumulate
from collections import Counter

def solve(n: int, a: list) -> int:
    l_s = list(accumulate(a))
    r_s = list(accumulate(reversed(a)))[::-1]
    d = Counter(r_s[2:])

    res = 0

    for i in range(n - 2):
        if l_s[i] == -1:
            if r_s[i + 1] == 0:
                res += n - i - 2
        else:
            q, rem = divmod(r_s[i + 1], l_s[i] + 1)

            if rem == 0:
                res += d[q]

        d[r_s[i + 2]] -= 1

    return res


def main(data: str) -> None:
    it = iter(data.split())
    for _ in range(int(next(it))):
        n = int(next(it))
        print(solve(n, [int(next(it)) for _ in range(n)]))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        for a, want in (([2, 6, 3], 1), ([2, 1, 5, 1, 2], 2), ([-2, 2, 0, 4, -2, -2], 2), ([-1, 3, -3, 2, -2], 4),
                        ([3, 1, 4, 2], 0), ([-1, 1, -1], 1), ([-1, 1, 2, 6, 3, 1, -1], 1)):
            assert solve(len(a), a) == want
        print("2294c.py: all tests passed")
