from math import gcd

def solve(n: int, a: list[int]) -> int:
    if len(a) < 2:
        return a[0]
    
    gcd_even = 0

    for i in range(0, n, 2):
        gcd_even = gcd(gcd_even, a[i])

    gcd_odd = 0

    for i in range(1, n, 2):
        gcd_odd = gcd(gcd_odd, a[i])

    if gcd_even > 1 and gcd_odd > 1:
        if all(a[i] % gcd_odd != 0 for i in range(0, n, 2)):
            return gcd_odd
        if all(a[i] % gcd_even != 0 for i in range(1, n, 2)):
            return gcd_even
        return 0
    elif gcd_even > 1:
        return gcd_even if all(a[i] % gcd_even != 0 for i in range(1, n, 2)) else 0
    elif gcd_odd > 1:
        return gcd_odd if all(a[i] % gcd_odd != 0 for i in range(0, n, 2)) else 0
    return 0


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = list(map(int, input().strip().split()))
        print(solve(n, a))