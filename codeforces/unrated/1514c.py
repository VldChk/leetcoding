from math import gcd, prod

def solve(n: int) -> tuple[int, list[int]]:
    res_list = [i for i in range(1, n) if gcd(i, n) == 1]

    t_list = res_list.copy()

    j = len(t_list)

    if j == 1:
        return 1, res_list

    while j > 1:
        if j % 2 == 1:
            t = t_list.pop()
            t_list[-1] *= t
            t_list[-1] %= n
            j -= 1
        t_list = [t_list[i] * t_list[i + 1] % n for i in range(0, j, 2)]
        j = len(t_list)

    r = t_list[0]
    if r == 1:
        res_value = len(res_list)
    else:
        res_value = len(res_list) - 1
        res_list.remove(r)

    return res_value, res_list


if __name__ == '__main__':
    n = int(input().strip())
    c, r = solve(n)
    print(c)
    print(*r)