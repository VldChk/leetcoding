"""
Codeforces 2290C - Books on a Shelf  (Round 1134, Div. 4, virtual)
https://codeforces.com/contest/2290/problem/C

Arrange n books of heights h in a row. A book is visible from a side if it is
strictly taller than every book between it and that side. Print the largest
possible number of books visible from at least one side, and one arrangement
achieving it. n <= 2*10^5.

Samples (heights -> count; any valid arrangement is accepted):
  [1, 2, 2, 3, 3, 3]                -> 5
  [5]                               -> 1
  [7, 7, 7]                         -> 2
  [4, 1, 3, 2]                      -> 4
  [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5] -> 10

Solution idea:
  A height can be seen at most once from each side, so the best possible is
  the sum of min(count, 2). Placing one copy of every height ascending and the
  remaining copies descending reaches it. O(n log n).
"""
import sys


def solve(a: list[int]) -> tuple[int, list[int]]:
    if len(a) == 1:
        return 1, a
    a.sort()
    taken = [False] * len(a)
    taken[0] = True
    r = 1
    res = [a[0]]

    for i in range(1, len(a)):
        if a[i] > a[i - 1]:
            r += 1
            res.append(a[i])
            taken[i] = True

    if len(a) > 1 and a[-2] < a[-1]:
        r -= 1

    for i in range(len(a)-1, -1, -1):
        if not taken[i]:
            if a[i] < res[-1]:
                r += 1
            res.append(a[i])

    return r + 1, res


def main(data: str) -> None:
    it = iter(data.split())
    for _ in range(int(next(it))):
        n = int(next(it))
        r, res = solve([int(next(it)) for _ in range(n)])
        print(r)
        print(*res)


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples; any arrangement with the right count is accepted
        for h, want in (([1, 2, 2, 3, 3, 3], 5), ([5], 1), ([7, 7, 7], 2), ([4, 1, 3, 2], 4),
                        ([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5], 10)):
            count, row = solve(h[:])
            seen = {i for i, x in enumerate(row) if x > max(row[:i], default=0) or x > max(row[i + 1:], default=0)}
            assert count == want == len(seen) and sorted(row) == sorted(h)
        print("2290c.py: all tests passed")
