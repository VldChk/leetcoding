"""
Codeforces 2289C - Problem from Ust-Katav  (Round 1137, Div. 2)
https://codeforces.com/contest/2289/problem/C

A subsegment of the permutation p is good if no other subsegment of the same
length has the same minimum. Count the good subsegments. n <= 2*10^5.

Samples (p -> answer):
  [1]                   -> 1
  [1, 2]                -> 3
  [3, 2, 4, 1]          -> 8
  [3, 7, 5, 1, 6, 4, 2] -> 14

Solution idea:
  Count the bad ones and subtract from n(n+1)/2. Take the segments whose
  minimum is p[m], with L choices of left end and R of right end. A length is
  shared by two or more of them only if L >= 2 and R >= 2 (m is a local
  minimum), and then every length but the shortest and longest is: that is
  L*R - 2 bad segments. A monotonic stack finds L and R. O(n) time and space.
"""
import sys


def solve(n: int, a: list[int]) -> int:
    stack = []

    res = 0

    for idx in range(n+1):
        while stack and (idx == n or a[idx] < a[stack[-1]]):
            top = stack.pop()
            prev = stack[-1] if stack else -1

            if 0 < top < n-1 and a[top] < a[top-1] and a[top] < a[top+1]:
                res += (top - prev) * (idx - top) - 2

        if idx < n:
            stack.append(idx)

    return ((n*(n+1))//2) - res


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
        for p, want in (([1], 1), ([1, 2], 3), ([3, 2, 4, 1], 8), ([3, 7, 5, 1, 6, 4, 2], 14)):
            assert solve(len(p), p) == want
        print("2289c.py: all tests passed")
