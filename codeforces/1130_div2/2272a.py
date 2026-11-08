def solve(n: int, k: int, a_list: list) -> str:
    def _mex(a_list: list, end_idx: int) -> int:
        seen = set()
        for i in range(end_idx + 1):
            seen.add(a_list[i])
        mex = 0
        while mex in seen:
            mex += 1
        return mex

    m = n - k + 1
    prefix = a_list[:m]

    x = _mex(prefix, m - 1)

    if x == m:
        return "-1"
    else:
        i = prefix.index(max(prefix))
        j = a_list.index(x)
        return " ".join(map(str, [i + 1, j + 1]))

if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, k = (int(x) for x in input().strip().split())
        a_list = [int(x) for x in input().strip().split()]
        print(solve(n, k, a_list))