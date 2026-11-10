"""
Codeforces 2278A - Fraction and Six  (Round 1131, Div. 3, virtual)
https://codeforces.com/contest/2278/problem/A

Strings p and q are the numerator and denominator of a fraction, with each
letter a variable. Letters can be reordered, and one occurrence in p can cancel
one occurrence of the same letter in q. Decide whether the fraction can simplify
to exactly "six" with nothing left in the denominator.

Sample (p, q -> answer):
  sinx,     n          -> YES
  xixsms,   mixsxim    -> NO
  fixtures, frute      -> YES
  abc,      def        -> NO
  sixty,    codeforces -> NO

Solution idea:
  Count the letters on both sides. If q holds any letter more often than p, the
  denominator can't clear, so the answer is NO. Otherwise cancel q out of p and
  compare what remains with the letters of "six". O(n + m) time.
"""
import sys
from collections import Counter


def solve(n: int, m: int, p: str, q: str) -> str:
    p_c = Counter(p)
    q_c = Counter(q)
    check_c = q_c - p_c
    if any(v > 0 for k, v in check_c.items()):
        return "NO"
    res_c = Counter("six")
    p_c.subtract(q_c)

    if p_c == res_c:
        return "YES"
    else:
        return "NO"


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n, m = map(int, next(it).split())
        p = next(it).strip()
        q = next(it).strip()
        out.append(solve(n, m, p, q))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2278/problem/A)
        assert solve(4, 1, "sinx", "n") == "YES"
        assert solve(6, 7, "xixsms", "mixsxim") == "NO"
        assert solve(8, 5, "fixtures", "frute") == "YES"
        assert solve(3, 3, "abc", "def") == "NO"
        assert solve(5, 10, "sixty", "codeforces") == "NO"
        print("2278a.py: all tests passed")
