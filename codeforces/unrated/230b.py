"""
Codeforces 230B - T-primes  (Round 142, Div. 2)  [rating 1300]
https://codeforces.com/problemset/problem/230/B

A positive integer is T-prime if it has exactly three distinct positive
divisors. For each of n numbers x (1 <= x <= 10^12), print YES if it is T-prime
and NO otherwise.

Sample (x -> answer):
  4 -> YES
  5 -> NO
  6 -> NO

Solution idea:
  Divisors pair up as d and x / d, so an odd count needs x to be a perfect
  square, whose root is the unpaired divisor. Three divisors leave room for
  nothing besides 1, the root and x, so x = p^2 for a prime p. Sieve primes
  once up to 2 * 10^6, which covers every root up to 10^6, and answer each
  query with an integer square root and a set lookup. O(1) per query after
  the sieve.
"""
import sys
from math import isqrt


max_range = 2 * 10 ** 6

SIEVE = [True] * (max_range + 1)

for i in range(2, int(max_range ** 0.5) + 1):
    if SIEVE[i]:
        for j in range(i * i, max_range + 1, i):
            SIEVE[j] = False

SIEVE[0] = SIEVE[1] = False

PRIMES = {i for i in range(max_range + 1) if SIEVE[i]}


def solve(n: int) -> str:
    root = isqrt(n)
    if root * root != n:
        return "NO"
    if root not in PRIMES:
        return "NO"

    return "YES"


def main(data: str) -> None:
    tokens = data.split()
    n = int(tokens[0])
    sys.stdout.write('\n'.join(solve(int(x)) for x in tokens[1:n + 1]) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/problemset/problem/230/B)
        assert solve(4) == "YES"
        assert solve(5) == "NO"
        assert solve(6) == "NO"
        print("230b.py: all tests passed")
