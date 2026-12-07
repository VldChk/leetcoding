def solve(n: int, a: list) -> list[int]:

    if sum(a) != 0:
        return [-1]

    res = [None] * (n+1)

    for i, x in enumerate(a, start=1):
        idx = n + 1 + x - i
        if idx < 0 or idx > n or res[idx] is not None:
            return [-1]
        res[idx] = i

    return res[1:]



if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = list(map(int, input().strip().split()))
        print(*solve(n, a))