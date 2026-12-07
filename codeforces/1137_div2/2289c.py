def solve(n: int, a: list[int]) -> int:
    stack = []

    res = 0

    for idx in range(n+1):
        while stack and (idx == n or a[idx] < a[stack[-1]]):
            top = stack.pop()
            prev = stack[-1] if stack else -1

            if 0 < top < n-1 and a[top] < a[top-1] and a[top] < a[top+1]:
                res += (top - prev) * (idx - top) - 2
        
        if idx < n:
            stack.append(idx)

    return ((n*(n+1))//2) - res
    



if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = list(map(int, input().strip().split()))
        print(solve(n, a))
