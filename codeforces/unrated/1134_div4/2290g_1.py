# The same code for G2 too
# The algorithm is correct and optimal
# G2 would fail on Python due to limitations of the language
# To pass tests, rewrite G2 in Rust/C++
"""
Codeforces 2290G1 - Lakeside Trail (Easy Version)  (Round 1134, Div. 4, virtual)
https://codeforces.com/contest/2290/problem/G1

A circular trail has n sections of heights h; section n neighbours section 1.
Its steepness is the largest height difference between neighbours. With at most
k units of earth, each raising one section by 1, find the smallest steepness
reachable. 3 <= n <= 2000 (also the sum over tests), 0 <= k <= 10^18,
1 <= h[i] <= 10^9. G2 differs only in size: n and their sum up to 10^6.

Samples (k, h -> steepness):
  3,   [1, 5, 2, 8]       -> 5
  5,   [2, 9, 4, 1, 6]    -> 4
  0,   [1, 4, 7]          -> 6
  100, [1, 10, 1]         -> 0
  5,   [4, 1, 1, 1, 1]    -> 2
  14,  [3, 6, 2, 4, 1, 5] -> 1

Solution idea:
  Binary search on the steepness d. For a given d the cheapest heights are
  forced: the highest section never needs earth, and walking from it both ways
  round, each section is lifted to at least (previous - d). d works if the lifts
  total at most k. O(n log D) time, D the largest initial difference, O(n) space.
"""
import sys


def solve(n: int, k: int, a: list) -> int:
    def is_feasible(limit: int) -> bool:
        b = a.copy()
        cost = 0

        for direction in (1, -1):
            for step in range(1, n):
                i = (peak + direction * step) % n
                prev = (i - direction) % n

                needed = b[prev] - limit

                if b[i] < needed:
                    cost += needed - b[i]

                    if cost > k:
                        return False

                    b[i] = needed

        return True
    if n < 2:
        return 0

    peak = max(range(n), key=a.__getitem__)

    lo = 0
    hi = max(
        abs(a[i] - a[(i + 1) % n])
        for i in range(n)
    )

    while lo < hi:
        mid = (lo + hi) // 2
        if is_feasible(mid):
            hi = mid
        else:
            lo = mid + 1

    return lo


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
        for k, h, want in ((3, [1, 5, 2, 8], 5), (5, [2, 9, 4, 1, 6], 4), (0, [1, 4, 7], 6),
                           (100, [1, 10, 1], 0), (5, [4, 1, 1, 1, 1], 2), (14, [3, 6, 2, 4, 1, 5], 1)):
            assert solve(len(h), k, h) == want
        print("2290g_1.py: all tests passed")
