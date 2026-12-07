"""
Codeforces 1594B - Special Numbers  (Round 747, Div. 2)  [rating 1100]
https://codeforces.com/problemset/problem/1594/B

A number is special if it is a sum of distinct non-negative powers of n. Print
the k-th smallest special number modulo 10^9+7. 2 <= n <= 10^9, 1 <= k <= 10^9.

Samples (n k -> answer):
  3 4     -> 9
  2 12    -> 12
  105 564 -> 3595374

Solution idea:
  Special numbers in increasing order match k = 1, 2, 3, ... written in
  binary: read the bits of k as digits in base n. O(log k) per test.
"""
import sys


def solve(n: int, k: int) -> int:
    length = k.bit_length()
    d = {0: 1}
    t = 1
    for i in range(1, length + 1):
        t = (t * n) % (10**9 + 7)
        d[i] = t

    res = 0
    for i in range(length):
        bit = (k >> i) & 1
        if bit:
            res += d[i]
            res %= (10**9 + 7)
    return res


def main(data: str) -> None:
    it = iter(data.split())
    for _ in range(int(next(it))):
        a, b = int(next(it)), int(next(it))
        print(solve(a, b))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        for n, k, want in ((3, 4, 9), (2, 12, 12), (105, 564, 3595374)):
            assert solve(n, k) == want
        print("1594b.py: all tests passed")
