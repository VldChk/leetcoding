"""
Codeforces 1514C - Product 1 Modulo N  (Round 716, Div. 2)  [rating 1600]
https://codeforces.com/problemset/problem/1514/C

Find the longest subsequence of [1, 2, ..., n-1] whose product is 1 modulo n.
Print its length and its elements in increasing order. 2 <= n <= 10^5.

Samples (any longest answer is accepted):
  5 -> 3 elements: 1 2 3
  8 -> 4 elements: 1 3 5 7

Solution idea:
  Only numbers coprime to n can take part. Their product P is itself coprime
  to n, so if P != 1, dropping the element P leaves product 1. P is computed
  by multiplying neighbours pairwise. O(n log n) for the gcds, O(n) space.
"""
import sys
from math import gcd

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


def main(data: str) -> None:
    c, r = solve(int(data))
    print(c)
    print(*r)


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples; any longest subsequence is accepted
        for n, want in ((5, 3), (8, 4)):
            count, seq = solve(n)
            assert count == want == len(seq) and seq == sorted(set(seq))
            product = 1
            for x in seq:
                assert 0 < x < n
                product = product * x % n
            assert product == 1
        print("1514c.py: all tests passed")
