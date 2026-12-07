def solve(n: int, a: list[int]) -> int:
    is_prev_odd = (a[0] % 2 == 1)
    res = 0
    for i in range(1, n):
        if is_prev_odd and a[i] % 2 == 0:
            res += 1
        is_prev_odd = (a[i] % 2 == 1)
    
    return res


if __name__ == '__main__':
    n = int(input().strip())
    a = list(map(int, input().strip().split(' ')))
    print(solve(n, a))