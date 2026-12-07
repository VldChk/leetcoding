import math

def solve(n: int) -> str:
    if n % 2 == 0 and n % 4 != 0:
        return "No"
    return "Yes"


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        print(solve(n))