"""
Codeforces 2274A - The Projections of Paco  (Round 1127, Div. 2)  [rating 800]
https://codeforces.com/contest/2274/problem/A

A token starts at 0 on a number line. Reflecting it about a point moves it
to the mirror position on the other side of that point. Choose the integer p
so that reflecting about p, a_1, ..., a_n, in this order, brings the token
back to exactly 0. Exactly one such p exists.

Sample (a -> p):
  [3]         -> 3
  [2 5]       -> -3
  [2 7 1]     -> -4
  [-3 0 -3 0] -> -6
  [0]         -> 0

Solution idea:
  A reflection about x sends y to 2x - y and is its own inverse, so undo the
  process from the end: start at 0 and reflect about a_n, ..., a_1 to get the
  position right after the reflection about p. That first reflection sent 0
  to 2p, so p is half of the result. O(n).
"""
import sys


def solve(n: int, a_list: list[int]) -> int:
    current_index = 0

    for i in range(n - 1, -1, -1):
        if a_list[i] > current_index:
            current_index = (a_list[i] + (a_list[i] - current_index))
        elif a_list[i] < current_index:
            current_index = (a_list[i] - (current_index - a_list[i]))

    return current_index // 2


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
        # Official samples (codeforces.com/contest/2274/problem/A)
        assert solve(1, [3]) == 3
        assert solve(2, [2, 5]) == -3
        assert solve(3, [2, 7, 1]) == -4
        assert solve(4, [-3, 0, -3, 0]) == -6
        assert solve(1, [0]) == 0
        print("2274a.py: all tests passed")
