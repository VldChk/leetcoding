"""
CodeChef GEVILY19 - Pen Switch  (Monday Munch, DSA Challenge 032)
https://www.codechef.com/DSAMONDAY032/problems/GEVILY19

N numbers are written in order, odd ones in green and even ones in red.
Count the switches from green to red (an odd number followed by an even one).

Samples:
  [1, 2, 3, 4, 5]       -> 2
  [3, 5, 2, 4, 6, 1, 8] -> 2
  [2, 4, 6, 8]          -> 0

Solution idea:
  One pass, remembering whether the previous number was odd.
  O(N) time, O(1) extra space.
"""
import sys


def solve(n: int, a: list[int]) -> int:
    is_prev_odd = (a[0] % 2 == 1)
    res = 0
    for i in range(1, n):
        if is_prev_odd and a[i] % 2 == 0:
            res += 1
        is_prev_odd = (a[i] % 2 == 1)

    return res


def main(data: str) -> None:
    values = list(map(int, data.split()))
    print(solve(values[0], values[1:]))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        assert solve(5, [1, 2, 3, 4, 5]) == 2
        assert solve(7, [3, 5, 2, 4, 6, 1, 8]) == 2
        assert solve(4, [2, 4, 6, 8]) == 0
        print("2_GEVILY.py: all tests passed")
