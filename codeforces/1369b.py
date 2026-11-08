"""
Codeforces 1369B - AccurateLee  (Round 652, Div. 2)  [rating 1200]
https://codeforces.com/problemset/problem/1369/B

Lee has a binary string s of length n. One move picks two adjacent
characters "10" and erases exactly one of them, and moves can be repeated.
A shorter string is cleaner, and among equal lengths the lexicographically
smaller one is cleaner. Print the cleanest reachable string.

Sample (s -> answer):
  0001111111 -> 0001111111
  0101       -> 001
  11001101   -> 01
  1110000000 -> 0
  1          -> 1

Solution idea:
  No move can touch the leading zeros or the trailing ones, because neither
  can be part of a "10" pair. If the first 1 sits after the last 0, the
  string is already sorted and no move exists. Otherwise everything from the
  first 1 through the last 0 can be collapsed, and leaving a single 0 there
  is both the shortest and the smallest choice. O(n) time.
"""
import sys


def solve(n: int, s: str) -> str:
    try:
        starting_idx = s.index('1')
    except ValueError:
        return s

    try:
        ending_idx = s.rindex('0')
    except ValueError:
        return s


    if ending_idx < starting_idx:
        return s

    return s[:starting_idx] + "0" + s[(ending_idx+1):]


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        s = next(it).strip()
        out.append(solve(n, s))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/problemset/problem/1369/B)
        assert solve(10, "0001111111") == "0001111111"
        assert solve(4, "0101") == "001"
        assert solve(8, "11001101") == "01"
        assert solve(10, "1110000000") == "0"
        assert solve(1, "1") == "1"
        print("1369b.py: all tests passed")
