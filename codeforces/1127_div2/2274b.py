"""
Codeforces 2274B - Prefix  (Round 1127, Div. 2)  [rating 1100]
https://codeforces.com/contest/2274/problem/B

For each i = 2..n in order, let s = a_1 + ... + a_{i-1} and replace a_i with
a_i - s, a_i or a_i + s. Over all choices, maximise max(a_1, ..., a_n).

Sample (a -> best maximum):
  [3 -5 1 -4 2] -> 24
  [-1 2]        -> 3
  [1 2 3]       -> 7
  [-2 -2 -2]    -> 4

Solution idea:
  Only the range of reachable prefix sums matters. The new element is largest
  as a - min_s or a + max_s, and from prefix sum s the next prefix sum can be
  a, a + s or a + 2s. So the extremes update as
  min_s' = a + 2 * min(0, min_s) and max_s' = a + 2 * max(0, max_s).
  O(n) time, O(1) space.
"""
import sys


def solve(n: int, a_list: list[int]) -> int:
    min_s = max_s = answer = a_list[0]

    for i in range(1, n):
        a = a_list[i]
        answer = max(answer, a - min_s, a + max_s)

        min_s, max_s = (
            a + 2 * min(0, min_s),
            a + 2 * max(0, max_s),
        )

    return answer


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        a_list = [int(x) for x in next(it).split()]
        out.append(str(solve(n, a_list)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2274/problem/B)
        assert solve(5, [3, -5, 1, -4, 2]) == 24
        assert solve(2, [-1, 2]) == 3
        assert solve(3, [1, 2, 3]) == 7
        assert solve(3, [-2, -2, -2]) == 4
        print("2274b.py: all tests passed")
