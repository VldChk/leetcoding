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


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = [int(x) for x in input().strip().split(' ')]
        print(*solve(n, a))