"""
Codeforces 2276B - Replace and Compress  (Educational Round 195)  [rating 1000]
https://codeforces.com/contest/2276/problem/B

Given a binary string, optionally flip one character at an index from 2 to
n - 1, then replace each maximal block of equal characters with a single
character. Count the different strings that can result.

Sample (s -> count):
  001       -> 1
  000       -> 2
  010       -> 2
  00010     -> 3
  100111011 -> 3
  001011010 -> 2
  1111      -> 2

Solution idea:
  The first and last characters are fixed and a compressed string alternates,
  so a result is determined by its length alone. Flipping s[i] changes nothing
  unless its neighbours are equal. If s[i] matches them, a new block appears
  and the length grows by 2. If it differs, its block merges away and the
  length drops by 2. So the answer is 1, plus 1 if growth is possible, plus 1
  if shrinking is. O(n).
"""
import sys


def solve(s: str) -> int:
    n = len(s)
    increase = False
    decrease = False
    for i in range(1, n-1):
        if s[i-1] == s[i+1]:
            if s[i] == s[i-1]:
                increase = True
            else:
                decrease = True
    return 1 + int(increase) + int(decrease)


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        s = next(it).strip()
        out.append(str(solve(s)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2276/problem/B)
        assert solve("001") == 1
        assert solve("000") == 2
        assert solve("010") == 2
        assert solve("00010") == 3
        assert solve("100111011") == 3
        assert solve("001011010") == 2
        assert solve("1111") == 2
        print("2276b.py: all tests passed")
