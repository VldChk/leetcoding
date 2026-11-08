def solve(a: int, b: int) -> int:
    if a > 0:
        return b-a
    
    if b < 0:
        return abs(a) - abs(b)
    
    if abs(a) == b:
        return 0
    
    return abs(abs(a) - b) - 1



if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        a, b = (int(x) for x in input().strip().split())
        print(solve(a, b))