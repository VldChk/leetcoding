def solve(a: list[int]) -> tuple[int, list[int]]:
    if len(a) == 1:
        return 1, a
    a.sort()
    taken = [False] * len(a)
    taken[0] = True
    r = 1
    res = [a[0]]

    for i in range(1, len(a)):
        if a[i] > a[i - 1]:
            r += 1
            res.append(a[i])
            taken[i] = True
    
    if len(a) > 1 and a[-2] < a[-1]:
        r -= 1
    
    for i in range(len(a)-1, -1, -1):
        if not taken[i]:
            if a[i] < res[-1]:
                r += 1
            res.append(a[i])

    return r + 1, res



if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = list(map(int, input().strip().split()))
        r, res = solve(a)
        print(r)
        print(*res)