"""
Codeforces 2284C2 - Disgusting + GCD (Checker Version)  (Round 1132, Div. 2)
https://codeforces.com/contest/2284/problem/C2

Given a <= b, one operation picks a positive x with gcd(a, x) = 1 and adds it
to a. Find a shortest sequence of operations turning a into b (it never needs
more than 15), and print its length and the x values. Any shortest sequence is
accepted.

Sample (a, b -> operations and one valid sequence):
  2 2         -> 0
  15 25       -> 2: 1 9
  2184 2200   -> 3: 11 2 3
  100000 10^9 -> 2: 1636673 998263327

Solution idea:
  Adding x to a is legal exactly when gcd(a, a + x) = 1, so a path is a chain
  of consecutive coprime values from a to b. It takes zero steps if a == b and
  one step if gcd(a, b) == 1. Two steps need a midpoint c coprime to both, so
  try the next prime above a that doesn't divide b. If that overshoots b, the
  gap is tiny, so scan every c in (a, b) directly. If no midpoint exists, scan
  for a b_star where b_star -> c -> b works and recurse on (a, b_star). Each
  test costs a bisect and some gcds, plus scans only when b - a is below a
  prime gap.
"""
import sys
from math import gcd

MAX_A = 2 * 10 ** 5

def build_primes(limit: int) -> list[int]:
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False
    return [i for i, prime in enumerate(is_prime) if prime and i > 1]

PRIMES = build_primes(MAX_A)

def get_next_prime_non_divisable(x: int, div: int) -> int:
    from bisect import bisect_right
    idx = bisect_right(PRIMES, x)
    while idx < len(PRIMES) and div % PRIMES[idx] == 0:
        idx += 1
    return PRIMES[idx]

def find_c(a: int, b: int) -> int | None:
    return next((c for c in range(a + 1, b)
                 if gcd(a, c) == 1 and gcd(c, b) == 1), None)


def solve(a: int, b: int) -> tuple[int, list[int]]:
    if a == b:
        return 0, []
    if gcd(a, b) == 1:
        return 1, [b - a]

    next_prime = get_next_prime_non_divisable(a, b)
    if next_prime < b:
        return 2, [next_prime - a, b - next_prime]

    c = find_c(a, b)
    if c is not None:
        return 2, [c - a, b - c]

    for b_star in range(a + 1, b - 1):
        c = find_c(b_star, b)
        if c is not None:
            steps, solution = solve(a, b_star)
            return steps + 2, solution + [c - b_star, b - c]

    # to shut up pyrefly
    return -1, []


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        a, b = (int(x) for x in next(it).split())
        steps, solution = solve(a, b)
        out.append(str(steps))
        if steps > 0:
            out.append(' '.join(map(str, solution)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2284/problem/C2)
        # Any shortest sequence is accepted, so check its length and each step.
        for a, b, expected in ((2, 2, 0), (15, 25, 2), (2184, 2200, 3), (100000, 10 ** 9, 2)):
            steps, solution = solve(a, b)
            assert steps == expected and len(solution) == expected
            current = a
            for x in solution:
                assert x > 0 and gcd(current, x) == 1
                current += x
            assert current == b
        print("2284c_2.py: all tests passed")
