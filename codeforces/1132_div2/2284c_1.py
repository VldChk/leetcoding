"""
Codeforces 2284C1 - Disgusting + GCD (Constructive Version)  (Round 1132, Div. 2)
https://codeforces.com/contest/2284/problem/C1

An array is disgusting if some pair has 1 < gcd(b_i, b_j) < min(b_i, b_j). One
operation picks an index i and an x with gcd(a_i, x) = 1, and adds x to a_i.
Using at most n + 10 operations whose x values sum to at most the sum of the
original array, make a not disgusting and print the result. Any valid array is
accepted.

Sample (a -> one valid result):
  [7 12]                -> 7 12
  [7 9 12]              -> 7 25 12
  [8 76 49 26 24 80 99] -> 9 77 50 27 25 81 100

Solution idea:
  Make every element a prime power. Two prime powers either share no prime, so
  their gcd is 1, or share one prime, so their gcd equals the smaller of them,
  and neither case is disgusting. Leave prime powers alone and replace every
  other a_i with the next prime p above it. That takes one operation, since
  gcd(a_i, p - a_i) = gcd(a_i, p) = 1, and Bertrand's postulate gives
  p - a_i < a_i, which keeps the total within budget. A sieve up to 2 * 10^5
  runs once, and each element costs one trial factorisation by primes up to
  sqrt(a_i) plus a bisect.
"""
import sys

MAX_A = 2* 10 ** 5 # spacing to guarantee enough primes for factorization

def build_primes(limit: int) -> list[int]:
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False
    return [i for i, prime in enumerate(is_prime) if prime and i > 1]

PRIMES = build_primes(MAX_A)

def get_prime_divisors(x: int) -> list[int]:
    divisors = []
    for p in PRIMES:
        if p * p > x:
            break
        if x % p == 0:
            divisors.append(p)
            while x % p == 0:
                x //= p
    if x > 1:
        divisors.append(x)
    return divisors


def get_next_prime(x: int) -> int:
    from bisect import bisect_right
    idx = bisect_right(PRIMES, x)
    return PRIMES[idx]


def solve(n: int, a: list[int]) -> list[int]:
    for i in range(n):
        prime_divisors = get_prime_divisors(a[i])
        if len(prime_divisors) == 1:
            continue
        else:
            a[i] = get_next_prime(a[i])
    return a


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        a = [int(x) for x in next(it).split()]
        out.append(' '.join(map(str, solve(n, a))))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2284/problem/C1)
        # Any valid array is accepted, so check the problem's rules directly.
        from itertools import combinations
        from math import gcd

        for a in ([7, 12], [7, 9, 12], [8, 76, 49, 26, 24, 80, 99]):
            b = solve(len(a), a.copy())
            assert all(y == x or gcd(x, y - x) == 1 for x, y in zip(a, b))
            assert sum(b) - sum(a) <= sum(a)
            assert not any(1 < gcd(x, y) < min(x, y) for x, y in combinations(b, 2))
        print("2284c_1.py: all tests passed")
