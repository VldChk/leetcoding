def solve(n: int, k: int, a_list: list) -> int:
    pref = [0] * (n + 1)

    for i in range(1, n + 1):
        pref[i] = (pref[i - 1] + a_list[i - 1]) % k

    freq = [0] * k
    ans = 0

    for r in range(k + 1, n + 1):
        # One more prefix becomes eligible
        j = r - k - 1
        freq[pref[j]] += 1

        # Count all eligible matching prefixes
        ans += freq[pref[r]]

    return ans


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, k = (int(x) for x in input().strip().split())
        a_list = [int(x) for x in input().strip().split()]
        print(solve(n, k, a_list))