"""
Codeforces 2289B - Problem from Chebarkul  (Round 1137, Div. 2)
https://codeforces.com/contest/2289/problem/B

Count the positions i in 1..k such that every subsequence of length k of the
array a has the same value at position i. 1 <= k <= n <= 2*10^5.

Samples (k, a -> answer):
  1, [1]                -> 1      1, [2, 2, 3]          -> 0
  2, [1, 1, 1, 1]       -> 2      2, [1, 2, 1, 2]       -> 0
  4, [4, 1, 4, 2]       -> 4      3, [1, 2, 2, 2, 5]    -> 1
  5, [1, 1, 2, 2, 1, 1] -> 3

Solution idea:
  Position i of a subsequence can come from any index in a window of length
  n-k+1 starting at i, so it is fixed exactly when that window holds one
  value. Count such windows by tracking the length of the current run of
  equal elements. O(n) time, O(1) space.
"""
import sys


def solve(n: int, k: int, a: list[int]) -> int:
    length = n - k + 1
    res = 0
    t = 0

    for i, x in enumerate(a):
        if i > 0 and x == a[i-1]:
            t += 1
        else:
            t = 1
        if t >= length:
            res += 1

    return res


def main(data: str) -> None:
    it = iter(data.split())
    for _ in range(int(next(it))):
        n, k = int(next(it)), int(next(it))
        print(solve(n, k, [int(next(it)) for _ in range(n)]))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        for k, a, want in ((1, [1], 1), (1, [2, 2, 3], 0), (2, [1, 1, 1, 1], 2), (2, [1, 2, 1, 2], 0),
                           (4, [4, 1, 4, 2], 4), (3, [1, 2, 2, 2, 5], 1), (5, [1, 1, 2, 2, 1, 1], 3)):
            assert solve(len(a), k, a) == want
        print("2289b.py: all tests passed")
