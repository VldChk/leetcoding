"""
CodeChef CHDATA - Cheaper Plan  (Monday Munch, DSA Challenge 032)
https://www.codechef.com/DSAMONDAY032/problems/CHDATA

Chef needs G GB of data. Plan A costs a flat F coins, plan B costs C coins
per GB. Print A if plan A is cheaper, B if plan B is, EQUAL if they tie.

Samples (F C G -> answer):
  500 20 10 -> B
  100 10 50 -> A
  300 30 10 -> EQUAL

Solution idea:
  Compare C * G with F. O(1).
"""
import sys


def solve(f: int, c: int, g: int) -> str:
    if c * g > f:
        return "A"
    elif c * g < f:
        return "B"
    else:
        return "EQUAL"


def main(data: str) -> None:
    f, c, g = map(int, data.split())
    print(solve(f, c, g))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        assert solve(500, 20, 10) == "B"
        assert solve(100, 10, 50) == "A"
        assert solve(300, 30, 10) == "EQUAL"
        print("1_CHDATA.py: all tests passed")
