"""
Codeforces 2294A - Domino String  (Round 1139, Div. 2)
https://codeforces.com/contest/2294/problem/A

You may repeatedly pick i with s[i] != s[i+1] and delete s[i+1]. Return the
smallest length the string can be reduced to. n <= 100.

Samples:
  aba -> 1     abaa -> 1     aabac -> 2     aaaa -> 4     zzxyzz -> 2

Solution idea:
  The first run of equal letters can never lose a letter, and everything
  after it can be deleted. The answer is the length of that run. O(n).
"""
import sys


def solve(n: int, s: str) -> int:
    i = 1
    while i < n and s[i] == s[i-1]:
        i += 1
    return i


def main(data: str) -> None:
    it = iter(data.split())
    for _ in range(int(next(it))):
        n = int(next(it))
        print(solve(n, next(it)))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        for s, want in (("aba", 1), ("abaa", 1), ("aabac", 2), ("aaaa", 4), ("zzxyzz", 2)):
            assert solve(len(s), s) == want
        print("2294a.py: all tests passed")
