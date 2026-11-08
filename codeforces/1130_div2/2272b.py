"""
Codeforces 2272B - Frogs Jump  (Round 1130, Div. 2)
https://codeforces.com/contest/2272/problem/B

A 2 x n grid holds at most one frog per cell and at least one frog per
column. Remove k frogs, then every remaining frog must jump once to an
adjacent cell inside the grid, all at the same time, and a cell may hold any
number of frogs. Afterwards the number of frogs in every row and every column
must be unchanged. Find the minimum k.

Sample (rows -> k):
  ff / oo   -> 0
  fo / of   -> 0
  fof / ofo -> 1
  f / o     -> 1

Solution idea:
  A column with two frogs looks after itself: they swap rows vertically, so
  the scan just skips it. A column with one frog has to be paired with the
  next one-frog column, possibly past two-frog columns. Scanning left to right
  pairs them greedily, and one unpaired column at the end costs one removal,
  so the answer is the parity of the number of one-frog columns. O(n).
"""
import sys


def solve(n: int, upper: str, lower: str) -> int:
    res = 0
    i = 0
    while i < n:
        if upper[i] == lower[i]:
            i += 1
        else:
            # we are at the end of grid
            if i + 1 == n:
                res += 1
                break
            else:
                j = i + 1
                while j < n and upper[j] == lower[j] and upper[j] == 'f':
                    j += 1
                if j == n:
                    res += 1
                    break

                i = j + 1
    return res


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        upper = next(it).strip()
        lower = next(it).strip()
        out.append(str(solve(n, upper, lower)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2272/problem/B)
        assert solve(2, "ff", "oo") == 0
        assert solve(2, "fo", "of") == 0
        assert solve(3, "fof", "ofo") == 1
        assert solve(1, "f", "o") == 1
        print("2272b.py: all tests passed")
