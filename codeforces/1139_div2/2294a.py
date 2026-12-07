def solve(n: int, s: str) -> int:
    i = 1
    while i < n and s[i] == s[i-1]:
        i += 1
    return i


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        s = input().strip()
        print(solve(n, s))