def solve(n: int, k: int) -> int:
    length = k.bit_length()
    d = {0: 1}
    t = 1
    for i in range(1, length + 1):
        t = (t * n) % (10**9 + 7)
        d[i] = t
    
    res = 0
    for i in range(length):
        bit = (k >> i) & 1
        if bit:
            res += d[i]
            res %= (10**9 + 7)
    return res


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, k = map(int, input().strip().split())
        print(solve(n, k))