"""
Codeforces 2294B - Koshary II  (Round 1139, Div. 2)
https://codeforces.com/contest/2294/problem/B

Starting at 0, make exactly k jumps of length 1, 2 or 3, never the same length
twice in a row. Can you land on x? 1 <= x, k <= 10^9.

Samples (x k -> answer):
  3 1 -> YES     2 2 -> NO      6 3 -> YES
  7 3 -> YES     9 3 -> NO      6 4 -> YES
  12 5 -> YES    13 5 -> YES    10 8 -> NO

Solution idea:
  The shortest total alternates 1 and 2, the longest alternates 3 and 2, and
  every total between them is reachable. Check that x is in that range. O(1).
"""
import sys


def solve(x: int, k: int) -> str:
    minimal_distance = k // 2 * 3 + k % 2
    maximal_distance = k // 2 * 5 + 3 * (k % 2)
    if minimal_distance <= x <= maximal_distance:
        return "YES"
    return "NO"


def main(data: str) -> None:
    it = iter(data.split())
    for _ in range(int(next(it))):
        a, b = int(next(it)), int(next(it))
        print(solve(a, b))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        for x, k, want in ((3, 1, "YES"), (2, 2, "NO"), (6, 3, "YES"), (7, 3, "YES"), (9, 3, "NO"),
                           (6, 4, "YES"), (12, 5, "YES"), (13, 5, "YES"), (10, 8, "NO")):
            assert solve(x, k) == want
        print("2294b.py: all tests passed")
