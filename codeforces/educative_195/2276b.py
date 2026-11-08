def solve(s: str) -> int:
    n = len(s)
    increase = False
    decrease = False
    for i in range(1, n-1):
        if s[i-1] == s[i+1]:
            if s[i] == s[i-1]:
                increase = True
            else:
                decrease = True
    return 1 + int(increase) + int(decrease)
        



if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        s = input().strip()
        print(solve(s))