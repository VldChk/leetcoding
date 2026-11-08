def solve(a: int, b: int) -> int:
    if a <= b:
        return -1
    else:
        return min(b, a-b)


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        a, b = (int(x) for x in input().strip().split())
        print(solve(a, b))