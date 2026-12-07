def solve(x: int, k: int) -> str:
    minimal_distance = k // 2 * 3 + k % 2
    maximal_distance = k // 2 * 5 + 3 * (k % 2)
    if minimal_distance <= x <= maximal_distance:
        return "YES"
    return "NO"


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        x, k = map(int, input().strip().split())
        print(solve(x, k))