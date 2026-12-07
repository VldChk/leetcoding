from itertools import accumulate
from collections import Counter

def solve(n: int, a: list) -> int:
    l_s = list(accumulate(a))
    r_s = list(accumulate(reversed(a)))[::-1]
    d = Counter(r_s[2:])

    res = 0
    
    for i in range(n - 2):
        if l_s[i] == -1:
            if r_s[i + 1] == 0:
                res += n - i - 2
        else:
            q, rem = divmod(r_s[i + 1], l_s[i] + 1)

            if rem == 0:
                res += d[q]

        d[r_s[i + 2]] -= 1

    return res


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = list(map(int, input().strip().split()))
        print(solve(n, a))