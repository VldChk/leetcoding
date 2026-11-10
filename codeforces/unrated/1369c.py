"""
Codeforces 1369C - RationalLee  (Round 652, Div. 2)  [rating 1400]
https://codeforces.com/problemset/problem/1369/C

Lee has n integers a and k friends, and friend i must receive exactly w[i] of
them, with every integer handed out once. A friend's happiness is the maximum
plus the minimum of what they receive. Print the largest possible total.

Sample (a, w -> answer):
  [1, 13, 7, 17],           [1, 3]       -> 48
  [10, 10, 10, 10, 11, 11], [3, 3]       -> 42
  [10^9, 10^9, 10^9, 10^9], [1, 1, 1, 1] -> 8000000000

Solution idea:
  Sort both lists descending and hand the integers out largest first, so the
  friend at the end of w always needs the fewest. Each integer does one job.
  If the last friend needs just one more, it closes them as their minimum
  (counted twice when w was 1). Otherwise, if a friend still has no maximum,
  it becomes the maximum of the next one. Otherwise it is filler for the last
  friend and counts for nothing, which sends the low values to the largest
  friends, where only one of them is ever counted. O(n log n) time.
"""
import sys


def solve(n: int, k: int, a: list[int], w: list[int]) -> int:
    a.sort(reverse=True)
    w.sort(reverse=True)
    res = 0

    mx = [None] * len(w)

    last_empty_seat = len(w) - 1

    for i in a:
        if w[-1] == 1:
            if mx[-1] is None:
                res += i * 2
                last_empty_seat -= 1
            else:
                res += i + mx[-1]
            w.pop()
            mx.pop()
            continue

        if last_empty_seat >= 0:
            mx[last_empty_seat] = i
            w[last_empty_seat] -= 1
            last_empty_seat -= 1
            continue

        w[-1] -= 1

    return res


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n, k = map(int, next(it).split())
        a = [int(x) for x in next(it).split()]
        w = [int(x) for x in next(it).split()]
        out.append(str(solve(n, k, a, w)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/problemset/problem/1369/C)
        assert solve(4, 2, [1, 13, 7, 17], [1, 3]) == 48
        assert solve(6, 2, [10, 10, 10, 10, 11, 11], [3, 3]) == 42
        assert solve(4, 4, [10 ** 9] * 4, [1, 1, 1, 1]) == 8000000000
        print("1369c.py: all tests passed")
