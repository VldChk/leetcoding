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


if __name__ == '__main__':
    t = int(input().strip())
    a = list(map(int, input().strip().split()))
    for i in a:
        print(solve(i))