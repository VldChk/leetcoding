"""
Codeforces 2290A - Three Piles  (Round 1134, Div. 4, virtual)
https://codeforces.com/contest/2290/problem/A

Three piles hold a <= b <= c stones. You must move exactly one stone from one
pile to another. Can all three end up equal? 1 <= a, b, c <= 10.

Samples (a b c -> answer):
  1 2 3 -> YES     2 2 2 -> NO     3 4 5 -> YES
  1 1 4 -> NO      8 9 10 -> YES   3 5 7 -> NO

Solution idea:
  One move works only from x-1, x, x+1: check for three consecutive sizes. O(1).
"""
import sys


def solve(a: list[int]) -> str:
    a.sort()
    if a[0] + 1 == a[1] and a[1] + 1 == a[2]:
        return "YES"
    return "NO"


def main(data: str) -> None:
    it = iter(data.split())
    for _ in range(int(next(it))):
        print(solve([int(next(it)) for _ in range(3)]))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        for a, want in (([1, 2, 3], "YES"), ([2, 2, 2], "NO"), ([3, 4, 5], "YES"),
                        ([1, 1, 4], "NO"), ([8, 9, 10], "YES"), ([3, 5, 7], "NO")):
            assert solve(a) == want
        print("2290a.py: all tests passed")
