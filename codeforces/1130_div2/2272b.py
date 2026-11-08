def solve(n: int, upper: str, lower: str) -> int:
    res = 0
    i = 0
    while i < n:
        if upper[i] == lower[i]:
            i += 1
        else:
            # we are at the end of grid
            if i + 1 == n:
                res += 1
                break
            else:
                j = i + 1
                while j < n and upper[j] == lower[j] and upper[j] == 'f':
                    j += 1
                if j == n:
                    res += 1
                    break
                
                i = j + 1
    return res


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        upper = input().strip()
        lower = input().strip()
        print(solve(n, upper, lower))