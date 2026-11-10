def solve(n: int, a: list[int]) -> int:
    if a == [1] * n:
        return -1
    elif all(x == 1 for x in a[1:-1]):
        return a[0] + a[-1] - 1
    else:
        return sum(a) - 1


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = list(map(int, input().strip().split()))
        print(solve(n ,a))
