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


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        a, b = (int(x) for x in input().strip().split(' '))
        steps, solution = solve(a, b)
        print(steps)
        if steps > 0:
            print(*solution)
