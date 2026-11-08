"""
Codeforces 2272C - Yet Another Black Cell Problem  (Round 1130, Div. 2)
https://codeforces.com/contest/2272/problem/C

Cells 0..10^9 start white, and the sorted cells a_1 < ... < a_n must end up
black. You may also choose at most x extra cells not in a. One operation
paints two distinct cells i and j with |i - j| <= k black, and only required
or chosen cells may ever be painted. Find the minimum k.

Sample (x; a -> k):
  0; [1 3]                        -> 2
  1; [1 3]                        -> 1
  1; [2 5 7]                      -> 2
  2; [0 6 8 10 13 14 16 19 25 31] -> 3

Solution idea:
  Binary search on k. For a fixed k, a required cell with another required
  cell within k needs no help. Every other cell is isolated and needs an extra
  cell beside it, but two consecutive isolated cells at most 2k apart can share
  one extra cell placed between them. A left-to-right greedy pairs isolated
  cells that way, and k works if the number of extras is at most x.
  O(n log A), where A is the coordinate range.
"""
import sys


def solve(n: int, x: int, a_list: list[int]) -> int:
    def _count_extra_dots(a_list: list[int], k: int) -> int:
        isolated = []
        for i in range(n):
            left = i > 0 and a_list[i] - a_list[i - 1] <= k
            right = i < n - 1 and a_list[i + 1] - a_list[i] <= k
            if not left and not right:
                isolated.append(a_list[i])

        count = 0
        j = 0

        while j < len(isolated):
            count += 1
            if (j + 1 < len(isolated) and isolated[j + 1] - isolated[j] <= 2*k):
                j += 2
            else:
                j += 1
        return count

    min_idx = 1
    max_idx = a_list[-1] - a_list[0]

    while min_idx < max_idx:
        mid = (min_idx + max_idx) // 2
        if _count_extra_dots(a_list, mid) <= x:
            max_idx = mid
        else:
            min_idx = mid + 1
    return min_idx


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n, x = (int(v) for v in next(it).split())
        a_list = [int(v) for v in next(it).split()]
        out.append(str(solve(n, x, a_list)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2272/problem/C)
        assert solve(2, 0, [1, 3]) == 2
        assert solve(2, 1, [1, 3]) == 1
        assert solve(3, 1, [2, 5, 7]) == 2
        assert solve(10, 2, [0, 6, 8, 10, 13, 14, 16, 19, 25, 31]) == 3
        print("2272c.py: all tests passed")
