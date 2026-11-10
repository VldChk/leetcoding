"""
Codeforces 2278C - Math and Physics  (Round 1131, Div. 3, virtual)
https://codeforces.com/contest/2278/problem/C

n cores stand in a line with masses a. One operation removes a core of mass at
least 2 and splits its mass into positive parts x + y: x goes to the left
neighbour and y to the right, and a part with no neighbour is lost. Print the
largest possible mass of a single remaining core, or -1 if one can't be reached.

Sample (a -> answer):
  [1, 2, 3, 4]    -> 9
  [1, 1, 1, 1, 1] -> -1
  [6, 7]          -> 12

Solution idea:
  If every core is 1, nothing can split, so the answer is -1. If a middle core
  is at least 2, it splits without losing mass and leaves both neighbours at
  least 2, so splits can stay inside the line until two cores remain. Only that
  last split loses mass, and it loses 1, giving sum(a) - 1. If the middle cores
  are all 1, only an end can split, and that stays true after each step, so all
  n - 1 splits lose 1, giving a[0] + a[-1] - 1. O(n) time.
"""
import sys


def solve(n: int, a: list[int]) -> int:
    if a == [1] * n:
        return -1
    elif all(x == 1 for x in a[1:-1]):
        return a[0] + a[-1] - 1
    else:
        return sum(a) - 1


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        a = [int(x) for x in next(it).split()]
        out.append(str(solve(n, a)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2278/problem/C)
        assert solve(4, [1, 2, 3, 4]) == 9
        assert solve(5, [1, 1, 1, 1, 1]) == -1
        assert solve(2, [6, 7]) == 12
        print("2278c.py: all tests passed")
