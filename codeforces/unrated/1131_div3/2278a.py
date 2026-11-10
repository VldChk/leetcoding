from collections import Counter
def solve(n: int, m: int, p: str, q: str) -> str:
    p_c = Counter(p)
    q_c = Counter(q)
    check_c = q_c - p_c
    if any(v > 0 for k, v in check_c.items()):
        return "NO"
    res_c = Counter("six")
    p_c.subtract(q_c)

    if p_c == res_c:
        return "YES"
    else:
        return "NO"


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, m = map(int, input().strip().split())
        p = input().strip()
        q = input().strip()
        print(solve(n, m, p, q))