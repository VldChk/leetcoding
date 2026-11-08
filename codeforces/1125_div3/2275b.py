def solve(n:int, s:str) -> tuple[str, int]:
    res = []
    stack = []
    for i, char in enumerate(s, start=1):
        if char == '1':
            stack.append(i)
        elif char == '2':
            if stack:
                stack.pop()
                res.append(i) # the index i is skipped
        else:
            continue
    res.extend(stack)
    res.sort()

    return (" ".join(map(str, res)), len(res))


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        s = input().strip()
        res = solve(n, s)
        print(res[1])
        print(res[0])