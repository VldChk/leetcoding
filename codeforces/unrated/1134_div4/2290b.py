"""
Codeforces 2290B - Stubborn Pen  (Round 1134, Div. 4, virtual)
https://codeforces.com/contest/2290/problem/B

A pen starts red and flips between red and blue after every letter. You may
also flip it by hand before any letter. Find the fewest manual flips needed so
that each letter of s (R or B) is written in its own color. n <= 100.

Samples:
  BRRBR -> 2     R -> 0     RBRB -> 0     BBB -> 3     RRBBRB -> 2

Solution idea:
  Track the color the pen would write next. If it differs from the letter,
  flip by hand (the automatic flip then restores the tracked color);
  otherwise the tracked color alternates. O(n) time, O(1) space.
"""
import sys


def solve(n: int, s: str) -> int:
    res = 0
    curr_state = "R"
    opposite_state = {"R": "B", "B": "R"}

    for ch in s:
        if ch != curr_state:
            res += 1
        else:
            curr_state = opposite_state[curr_state]

    return res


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
        for s, want in (("BRRBR", 2), ("R", 0), ("RBRB", 0), ("BBB", 3), ("RRBBRB", 2)):
            assert solve(len(s), s) == want
        print("2290b.py: all tests passed")
