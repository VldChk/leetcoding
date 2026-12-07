def solve(n: int, k: int, a: list[int]) -> int:
    length = n - k + 1
    res = 0
    t = 0

    for i, x in enumerate(a):
        if i > 0 and x == a[i-1]:
            t += 1
        else:
            t = 1
        if t >= length:
            res += 1

    return res


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, k = map(int, input().strip().split())
        a = list(map(int, input().strip().split()))
        print(solve(n, k, a))