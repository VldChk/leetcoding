"""
Codeforces 2275D - Precision Alignment  (Round 1125, Div. 3)  [rating 1300]
https://codeforces.com/contest/2275/problem/D

Each of n labs has readings (a, b, c). One action picks a lab and applies
one of c += sgn(a - b), b += sgn(a - c) or a += sgn(b - c). With at most k
actions in total, maximise the minimum over all labs of a + b + c.

Sample (labs; k -> best minimum):
  (-3 -1 -2) (1 3 5) (2 4 6);            k = 4     -> -2
  (6 4 2) (6 7 0) (7 6 0);               k = 4     -> 14
  (4 4 4) (1 5 9) (-10^9 0 10^9);        k = 10^18 -> 12
  (1 2 3) (0 0 5);                       k = 4     -> 6
  (2 1 0) (4 4 5) (1 5 9) (7 -2 1);      k = 3     -> 6

Solution idea:
  A lab with a > b or b > c has a move that raises its sum by 1 and can
  repeat it forever. A lab with a == b == c is frozen, since every sgn is 0.
  Any other lab has a <= b <= c, so each move lowers its sum or does nothing:
  it needs d = min(b - a, c - b) + 1 lowering moves before a raising move
  appears and d more to climb back, so unlocking it costs 2d actions.
  Sort the labs by sum and raise the lowest group level by level. A lab
  joining the group pays its unlock once, and each level then costs one
  action per lab in the group. Stop when a frozen lab joins, because the
  minimum can't pass it, or when k can't fund the next full level, in which
  case the leftover actions are spread evenly. O(n log n).
"""
import sys


def solve(abc_list: list[tuple[int, int, int]], k: int) -> int:
    INF = float("inf")

    def steps_to_positive(a: int, b: int, c: int) -> int | float:
        if a == b == c:
            return INF

        if a > b or b > c:
            return 0

        return min(b - a, c - b) + 1

    arr = [
        (a + b + c, (a, b, c), steps_to_positive(a, b, c))
        for a, b, c in abc_list
    ]

    arr.sort(key=lambda x: x[0])

    n = len(arr)

    level = arr[0][0]

    i = 0
    count = 0

    activation_cost = 0

    while True:
        while i < n and arr[i][0] == level:
            d = arr[i][2]
            count += 1

            if d == INF:
                return level

            activation_cost += 2 * d
            i += 1

        if i == n:
            if k < activation_cost:
                return level

            k -= activation_cost
            return level + k // count

        next_level = arr[i][0]
        diff = next_level - level

        needed = activation_cost + count * diff

        if k < needed:
            if k < activation_cost:
                return level

            k -= activation_cost
            return level + k // count

        k -= needed
        level = next_level

        activation_cost = 0


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n, k = map(int, next(it).split())
        abc_list = []
        for _ in range(n):
            abc_list.append(tuple(int(x) for x in next(it).split()))
        out.append(str(solve(abc_list, k)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2275/problem/D)
        assert solve([(-3, -1, -2), (1, 3, 5), (2, 4, 6)], 4) == -2
        assert solve([(6, 4, 2), (6, 7, 0), (7, 6, 0)], 4) == 14
        assert solve([(4, 4, 4), (1, 5, 9), (-10 ** 9, 0, 10 ** 9)], 10 ** 18) == 12
        assert solve([(1, 2, 3), (0, 0, 5)], 4) == 6
        assert solve([(2, 1, 0), (4, 4, 5), (1, 5, 9), (7, -2, 1)], 3) == 6
        print("2275d.py: all tests passed")
