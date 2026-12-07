def solve(n: int, a: list) -> int:
    B = 7
    M = 1 << B

    cnt = [0] * B
    forced_or = [0] * B
    total_or = 0

    for x in a:
        total_or |= x

        for j in range(B):
            if x & (1 << j):
                cnt[j] += 1
                forced_or[j] |= x

    values = set(a)

    dp = [2**62] * M
    dp[0] = 0

    for mask in range(1, M):
        for x in values:
            remaining = mask & ~x

            if remaining != mask:
                dp[mask] = min(dp[mask], 1 + dp[remaining])

    best = n

    for j in range(B):
        if cnt[j] == 0:
            continue

        higher = total_or & ~((1 << (j + 1)) - 1)

        missing = higher & ~forced_or[j]

        destruction_cost = cnt[j]
        filler_cost = dp[missing]

        best = min(best, destruction_cost + filler_cost)
    
    return n - best



if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = list(map(int, input().strip().split()))
        print(solve(n, a))