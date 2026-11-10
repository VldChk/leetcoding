from math import gcd

def solve(n: int, a: list[int]) -> int:
    mn = min(a)
    a = [x - mn for x in a]

    g = 0

    for x in a:
        if x == 0:
            continue
        g = gcd(g, x)
    return g if g > 0 else -1


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = list(map(int, input().strip().split()))
        print(solve(n, a))