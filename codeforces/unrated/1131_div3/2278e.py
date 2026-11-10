def solve(n: int, a: list[int]) -> int:
    if n == 1:
        return a[0]
 
    if all(x >= 0 for x in a):
        return sum(a)
 
    b = [a[i] * -1 if i % 2 == 1 else a[i] for i in range(n)]
    b.sort(reverse=True)

    total = sum(b[j] for j in range(n//2 + n % 2)) - sum(b[j] for j in range(n//2 + n % 2, n))
    return total


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = list(map(int, input().strip().split()))
        print(solve(n ,a))