"""
Codeforces 2284A1 - 15K4JR3B (Easy Version)  (Round 1132, Div. 2)
https://codeforces.com/contest/2284/problem/A1

Points A, B and C start at the origin. Perform exactly n operations, each
moving one point by 1 along one axis. Find the maximum doubled area of
triangle ABC.

Sample (n -> answer):
  2   -> 1
  5   -> 6
  15  -> 56
  43  -> 462
  769 -> 147840

Solution idea:
  Keep A at the origin and walk B along one axis and C along the other. The
  doubled area of that right triangle is the product of its legs, whose
  lengths sum to n, and the product is largest when they are balanced:
  ceil(n / 2) * floor(n / 2). O(1).
"""
import sys


def solve(n: int) -> int:
    return (n // 2 + n % 2) * (n // 2)


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        out.append(str(solve(n)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2284/problem/A1)
        assert solve(2) == 1
        assert solve(5) == 6
        assert solve(15) == 56
        assert solve(43) == 462
        assert solve(769) == 147840
        print("2284a_1.py: all tests passed")
