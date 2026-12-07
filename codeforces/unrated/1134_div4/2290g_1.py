# The same code for G2 too
# The algorithm is correct and optimal
# G2 would fail on Python due to limitations of the language
# To pass tests, rewrite G2 in Rust/C++

def solve(n: int, k: int, a: list) -> int:
    def is_feasible(limit: int) -> bool:
        b = a.copy()
        cost = 0

        for direction in (1, -1):
            for step in range(1, n):
                i = (peak + direction * step) % n
                prev = (i - direction) % n

                needed = b[prev] - limit

                if b[i] < needed:
                    cost += needed - b[i]

                    if cost > k:
                        return False

                    b[i] = needed

        return True
    if n < 2:
        return 0
    
    peak = max(range(n), key=a.__getitem__)

    lo = 0
    hi = max(
        abs(a[i] - a[(i + 1) % n])
        for i in range(n)
    )

    while lo < hi:
        mid = (lo + hi) // 2
        if is_feasible(mid):
            hi = mid
        else:
            lo = mid + 1

    return lo










if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, k = map(int, input().strip().split())
        a = list(map(int, input().strip().split()))
        print(solve(n, k, a))