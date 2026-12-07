"""
Codeforces 2294D - Drama  (Round 1139, Div. 2)
https://codeforces.com/contest/2294/problem/D

Reorder a to maximise the number of split points i (1 <= i < n) where the OR
of the first i elements is greater than the OR of the rest.
n <= 10^5, 0 <= a[i] < 2^7.

Samples (a -> answer):
  [9, 9]                                        -> 0
  [6, 10, 3]                                    -> 2
  [3, 10, 6, 12, 5]                             -> 3
  [9, 3, 11, 4, 13, 10]                         -> 4
  [48, 40, 20, 2, 36, 24, 33, 9]                -> 5
  [72, 1, 120, 26, 100, 66, 68, 88, 98, 36, 20] -> 8

Solution idea:
  Once a split is good all later ones are, so find the shortest winning
  prefix. Choose the bit j that decides the comparison: the prefix takes every
  element holding bit j, plus the fewest extra elements covering the higher
  bits those lack (a small set cover over the 128 masks). The answer is n
  minus the cheapest such prefix. O(7n + 128^2) per test.
"""
import sys


def solve(n: int, a: list) -> int:
    B = 7
    M = 1 << B

    cnt = [0] * B
    forced_or = [0] * B
    total_or = 0

    for x in a:
        total_or |= x

        for j in range(B):
            if x & (1 << j):
                cnt[j] += 1
                forced_or[j] |= x

    values = set(a)

    dp = [2**62] * M
    dp[0] = 0

    for mask in range(1, M):
        for x in values:
            remaining = mask & ~x

            if remaining != mask:
                dp[mask] = min(dp[mask], 1 + dp[remaining])

    best = n

    for j in range(B):
        if cnt[j] == 0:
            continue

        higher = total_or & ~((1 << (j + 1)) - 1)

        missing = higher & ~forced_or[j]

        destruction_cost = cnt[j]
        filler_cost = dp[missing]

        best = min(best, destruction_cost + filler_cost)

    return n - best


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
        for a, want in (([9, 9], 0), ([6, 10, 3], 2), ([3, 10, 6, 12, 5], 3), ([9, 3, 11, 4, 13, 10], 4),
                        ([48, 40, 20, 2, 36, 24, 33, 9], 5), ([72, 1, 120, 26, 100, 66, 68, 88, 98, 36, 20], 8)):
            assert solve(len(a), a) == want
        print("2294d.py: all tests passed")
