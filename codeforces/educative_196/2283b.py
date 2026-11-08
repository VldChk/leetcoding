"""
Codeforces 2283B - Rhythmic String  (Educational Round 196)
https://codeforces.com/contest/2283/problem/B

A binary string is periodic if s_i = s_{i+k} for some k, and the smallest such
k is its period p. It is rhythmic if its first p characters contain exactly one
1. Starting from 10^18 zeros, every a_i turns the characters at multiples of
a_i into ones. Remove as few elements of a as possible so that the resulting
string is rhythmic.

Sample (a -> removed):
  [3 7 5 3]    -> 2
  [4 8 12]     -> 0
  [6 10 20 30] -> 1
  [2 3 5]      -> 2

Solution idea:
  The string is rhythmic exactly when its ones are the multiples of one value
  d, so d must be the smallest kept element and every other kept element must
  be a multiple of it. Sort a, and for each element add one to every candidate
  dividing it. An element with no such divisor becomes a new candidate. A
  multiple of a candidate needn't start its own group, because that group would
  be a subset. The answer is n minus the largest group. O(n^2) in the worst
  case, which is fine for n <= 5000.
"""
import sys


def solve(a: list[int], n: int) -> int:
    div: dict[int, int] = {}

    a.sort()

    # brute force
    for i in a:
        is_in_d = False
        for d in div:
            if i % d == 0:
                div[d] += 1
                is_in_d = True
        if not is_in_d:
            div[i] = 1
    return n - max(div.values())


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        a = [int(x) for x in next(it).split()]
        out.append(str(solve(a, n)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2283/problem/B)
        assert solve([3, 7, 5, 3], 4) == 2
        assert solve([4, 8, 12], 3) == 0
        assert solve([6, 10, 20, 30], 4) == 1
        assert solve([2, 3, 5], 3) == 2
        print("2283b.py: all tests passed")
