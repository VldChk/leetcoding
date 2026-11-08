def solve(n: int) -> list[int]:
    res = [0] * n

    res[n - 1] = 1

    m = 0
    for x in range(1, n):
        m ^= x
    m ^= 2 * n

    for i in range(n.bit_length() - 1, 0, -1):

        if (m & (1 << i)) == 0:

            x = 1 << (i - 1)
            res[x - 1] = 1

            m ^= x
            m ^= 2 * x

    return res


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n= int(input().strip())
        print(*solve(n))