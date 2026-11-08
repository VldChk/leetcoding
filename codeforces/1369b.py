def solve(n: int, s: str) -> str:
    try:
        starting_idx = s.index('1')
    except ValueError:
        return s
    
    try:
        ending_idx = s.rindex('0')
    except ValueError:
        return s

    
    if ending_idx < starting_idx:
        return s
    
    return s[:starting_idx] + "0" + s[(ending_idx+1):]


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        s = input().strip()
        print(solve(n, s))