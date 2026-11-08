def solve(a: list[int]) -> int:
    a.sort(reverse=True)
    x = 0
    y = 0
    for i in a:
        curr = 2**i
        if x < y:
            x += curr
        else:
            y += curr
    return x*y

if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = [int(x) for x in input().strip().split(' ')]
        print(solve(a))