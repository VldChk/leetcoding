"""
Codeforces 2278D - Lock and Unlock  (Round 1131, Div. 3, virtual)
https://codeforces.com/contest/2278/problem/D

One operation locks k chosen elements of a at a cost of k, then adds 1 to every
unlocked element or subtracts 1 from every unlocked element. Print the minimum
total cost to make all elements equal and, among the ways with that cost, the
minimum number of operations.

Sample (a -> cost, operations):
  [1, 2, 3]                   -> 2, 2
  [-1, -1]                    -> 0, 0
  [18, -2, 9, 11]             -> 22, 20
  [9, 9, 8, 2, 4, 4, 3, 5, 3] -> 19, 7
  [6, 67, 7]                  -> 61, 61

Solution idea:
  Sort, group equal values, and close the range from both ends with two
  pointers. Locking the top group while the rest rise closes the top gap at
  max_count per step, and locking the bottom group while the rest fall closes
  the bottom gap at min_count per step, so always move the side with the smaller
  group. Each gap closes once at one operation per unit, so the operation count
  ends at max(a) - min(a). O(n log n) time, O(n) space.
"""
import sys
from itertools import groupby


def solve(n: int, a: list[int]) -> list[int]:
    a.sort()
    groups = [(x, len(list(g))) for x, g in groupby(a)]

    l, r = 0, len(groups) - 1
    min_count = groups[l][1]
    max_count = groups[r][1]

    cost = 0
    operations = 0

    while l < r:
        min_gap = groups[l + 1][0] - groups[l][0]
        max_gap = groups[r][0] - groups[r - 1][0]

        if max_count < min_count or (
            max_count == min_count and max_gap <= min_gap
        ):
            # Lock maximums, increment everything else
            cost += max_count * max_gap
            operations += max_gap

            r -= 1
            max_count += groups[r][1]

        else:
            # Lock minimums, decrement everything else
            cost += min_count * min_gap
            operations += min_gap

            l += 1
            min_count += groups[l][1]

    return [cost, operations]


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        a = [int(x) for x in next(it).split()]
        out.append(' '.join(map(str, solve(n, a))))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2278/problem/D)
        assert solve(3, [1, 2, 3]) == [2, 2]
        assert solve(2, [-1, -1]) == [0, 0]
        assert solve(4, [18, -2, 9, 11]) == [22, 20]
        assert solve(9, [9, 9, 8, 2, 4, 4, 3, 5, 3]) == [19, 7]
        assert solve(3, [6, 67, 7]) == [61, 61]
        print("2278d.py: all tests passed")
