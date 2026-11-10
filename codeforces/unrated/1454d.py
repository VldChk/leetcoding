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


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        r = solve(n)
        print(len(r))
        print(*r)