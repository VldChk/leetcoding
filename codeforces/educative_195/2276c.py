"""
Codeforces 2276C - Subarrays  (Educational Round 195)  [rating 1100]
https://codeforces.com/contest/2276/problem/C

Given an array and k < n, count the subarrays whose sum is divisible by k and
whose length is strictly greater than k.

Sample (k; a -> count):
  2; [2 1 3 1 4]         -> 2
  3; [1 1 1 1 1 1 1 1 1] -> 5
  3; [2 8 5 7]           -> 0

Solution idea:
  A subarray (l, r] has a sum divisible by k exactly when pref[l] and pref[r]
  are equal modulo k. Its length r - l must exceed k, so l <= r - k - 1. Sweep
  r, add each newly eligible prefix to a frequency table of residues, and add
  the count for pref[r]'s residue. O(n + k) = O(n), since k < n.
"""
import sys


def solve(n: int, k: int, a_list: list) -> int:
    pref = [0] * (n + 1)

    for i in range(1, n + 1):
        pref[i] = (pref[i - 1] + a_list[i - 1]) % k

    freq = [0] * k
    ans = 0

    for r in range(k + 1, n + 1):
        # One more prefix becomes eligible
        j = r - k - 1
        freq[pref[j]] += 1

        # Count all eligible matching prefixes
        ans += freq[pref[r]]

    return ans


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n, k = (int(x) for x in next(it).split())
        a_list = [int(x) for x in next(it).split()]
        out.append(str(solve(n, k, a_list)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2276/problem/C)
        assert solve(5, 2, [2, 1, 3, 1, 4]) == 2
        assert solve(9, 3, [1, 1, 1, 1, 1, 1, 1, 1, 1]) == 5
        assert solve(4, 3, [2, 8, 5, 7]) == 0
        print("2276c.py: all tests passed")
