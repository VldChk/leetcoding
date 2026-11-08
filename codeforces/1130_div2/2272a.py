"""
Codeforces 2272A - Maximize One MEX  (Round 1130, Div. 2)
https://codeforces.com/contest/2272/problem/A

a is a permutation of 0..n-1. After at most one swap, let
f_i = mex(a_1, ..., a_i), and maximise the k-th largest of f_1..f_n. Print
the two 1-based indices to swap, or -1 if no swap is needed. Any optimal
answer is accepted.

Sample (k; a -> swap):
  1; [0 1 2 3 4] -> -1
  2; [2 0 1]     -> 1 3
  2; [0 2 1 4 3] -> 4 5

Solution idea:
  f never decreases, so the k-th largest value is f_m with m = n - k + 1. If
  the first m elements already have mex m, it can't be improved, so print -1.
  Otherwise their mex x lives outside the prefix: swap it in for the prefix's
  largest value, which is at least m and so can't help the mex. O(n).
"""
import sys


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


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n, k = (int(x) for x in next(it).split())
        a_list = [int(x) for x in next(it).split()]
        out.append(solve(n, k, a_list))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2272/problem/A)
        assert solve(5, 1, [0, 1, 2, 3, 4]) == "-1"
        assert solve(3, 2, [2, 0, 1]) == "1 3"
        assert solve(5, 2, [0, 2, 1, 4, 3]) == "4 5"
        print("2272a.py: all tests passed")
