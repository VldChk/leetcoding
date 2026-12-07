# cook your dish here
def solve(f: int, c: int, g: int) -> str:
    if c * g > f:
        return "A"
    elif c * g < f:
        return "B"
    else:
        return "EQUAL"



if __name__ == '__main__':
    f, c, g = map(int, input().strip().split())
    print(solve(f, c, g))