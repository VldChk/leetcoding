"""
Codeforces 2289A - Problem from Dolgoderevenskoye  (Round 1137, Div. 2)
https://codeforces.com/contest/2289/problem/A

There is one card for every divisor of x. Players take turns removing a card,
Artem first. After the first move, each card must have the opposite parity to
the one just removed. Whoever cannot move loses. Does Artem win?
1 <= x <= 10^18.

Samples (x -> answer):
  1 -> Yes      2 -> No       6 -> No      12 -> Yes     8 -> Yes
  31 -> Yes     74 -> No      75 -> Yes    1111111111 -> Yes
  998244358989466118 -> No

Solution idea:
  Parities alternate, so what matters is how many odd and even divisors there
  are. Starting in the larger group wins; equal groups mean the second player
  moves last. The groups are equal exactly when x has one factor of 2, that
  is x % 4 == 2. O(1) per test.
"""
import sys


def solve(n: int) -> str:
    if n % 2 == 0 and n % 4 != 0:
        return "No"
    return "Yes"


def main(data: str) -> None:
    it = iter(data.split())
    for _ in range(int(next(it))):
        print(solve(int(next(it))))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        xs = [1, 2, 6, 12, 8, 31, 74, 75, 1111111111, 998244358989466118]
        want = ["Yes", "No", "No", "Yes", "Yes", "Yes", "No", "Yes", "Yes", "No"]
        assert [solve(x) for x in xs] == want
        print("2289a.py: all tests passed")
