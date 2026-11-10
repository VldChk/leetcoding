def solve(a: list[int]) -> str:
    mx = max(a)
    idx = a.index(mx)
    if idx == 0:
        return "P" * sum(a)
    elif idx == 1:
        return "R" * sum(a)
    else:
        return "S" * sum(a)


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        a = list(map(int, input().strip().split()))
        print(solve(a))