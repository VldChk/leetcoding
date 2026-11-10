"""
Codeforces 1454D - Number into Sequence  (Round 686, Div. 3)  [rating 1300]
https://codeforces.com/problemset/problem/1454/D

Given n > 1, find the longest sequence a_1, ..., a_k where every term is
greater than 1, the product is n, and each term divides the next. Print k and
the sequence. Any valid sequence is accepted.

Sample (n -> k, one valid sequence):
  2          -> 1, [2]
  360        -> 3, [2, 2, 90]
  4999999937 -> 1, [4999999937]
  4998207083 -> 1, [4998207083]

Solution idea:
  Every term is a multiple of the first, so a prime p of the first term
  appears in all k terms, and k can't exceed the largest exponent e of any
  prime in n. Factor n by trial division and reach that bound with p repeated
  e - 1 times followed by n / p^(e - 1), which each earlier term divides.
  O(sqrt(n)) time.
"""
import sys


def split_prime_factors(n: int) -> dict[int, int]:
    factors = {}
    i = 2
    while i * i <= n:
        count = 0
        while n % i == 0:
            n //= i
            count += 1
        if count > 0:
            factors[i] = count
        i += 1
    if n > 1:
        factors[n] = 1
    return factors


def solve(n: int) -> list[int]:
    factors = split_prime_factors(n)

    res = []

    mx_count = max(factors.values(), default=0)

    mx_factor = [k for k, v in factors.items() if v == mx_count][0]

    res = [mx_factor] * (mx_count - 1)

    remaining = n // (mx_factor ** (mx_count - 1))
    res.append(remaining)
    return res


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        r = solve(n)
        out.append(str(len(r)))
        out.append(' '.join(map(str, r)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/problemset/problem/1454/D)
        # Any valid sequence is accepted, so check its length and the rules.
        from math import prod
        for n, k in ((2, 1), (360, 3), (4999999937, 1), (4998207083, 1)):
            seq = solve(n)
            assert len(seq) == k and all(x > 1 for x in seq) and prod(seq) == n
            assert all(b % a == 0 for a, b in zip(seq, seq[1:]))
        print("1454d.py: all tests passed")
