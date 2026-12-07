def solve(a: list[int]) -> str:
    a.sort()
    if a[0] + 1 == a[1] and a[1] + 1 == a[2]:
        return "YES"
    return "NO"


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        a = list(map(int, input().strip().split()))
        print(solve(a))