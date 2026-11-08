def solve(n: int) -> int:
    return (n // 2 + n % 2) * (n // 2)


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n= int(input().strip())
        print(solve(n))