"""
Codeforces 2290D - Letters Down  (Round 1134, Div. 4, virtual)
https://codeforces.com/contest/2290/problem/D

One operation picks a letter other than 'a' and turns ALL its occurrences into
the previous letter. Find the fewest operations that make s a palindrome.
n <= 2*10^5.

Samples:
  abca -> 1     abdc -> 3     racecar -> 0     cbad -> 2     zaza -> 25

Solution idea:
  Making letters u < v equal needs every step between u and v, and one
  operation provides one step. So merge the ranges [u, v] of all mismatched
  mirror pairs and add up their lengths. At most 13 disjoint ranges exist, so
  O(n) time and O(1) space.
"""
import sys


def solve(n: int, s: str) -> int:
    intervals = []

    for i in range (n//2):
        if s[i] != s[n-i-1]:
            curr_interval = sorted([s[i], s[n-i-1]])
            n_intervals = []
            for j in range(len(intervals)):
                # merge if overlapping
                int = intervals[j]
                if curr_interval[0] <= int[1] and curr_interval[1] >= int[0]:
                    curr_interval = [min(curr_interval[0], int[0]), max(curr_interval[1], int[1])]
                    if curr_interval[0] == 'a' and curr_interval[1] == 'z':
                        return 25
                    continue
                n_intervals.append(int)
            else:
                n_intervals.append(curr_interval)
            intervals = sorted(n_intervals)
    res = 0
    for interval in intervals:
        res += ord(interval[1]) - ord(interval[0])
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
        for s, want in (("abca", 1), ("abdc", 3), ("racecar", 0), ("cbad", 2), ("zaza", 25)):
            assert solve(len(s), s) == want
        print("2290d.py: all tests passed")
