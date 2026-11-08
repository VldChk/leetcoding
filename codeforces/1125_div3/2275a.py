from math import isqrt

def pairs(c2):
    c = isqrt(c2)
    assert c * c == c2

    ans = []

    for a in range(isqrt(c2 // 2) + 1):
        b2 = c2 - a * a
        b = isqrt(b2)

        if b * b == b2:
            return (a, b)

    return (0, isqrt(c2))


def solve(a:int, b:int, r:int) -> tuple[int, int]:
    dist_a, dist_b = pairs(r * r)

    return (a - dist_a, b - dist_b)


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        a, b, r = (int(x) for x in input().strip().split())
        res = solve(a, b, r)
        res = " ".join(map(str, res))
        print(res)
