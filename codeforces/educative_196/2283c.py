"""
Codeforces 2283C - Big XOR  (Educational Round 196)
https://codeforces.com/contest/2283/problem/C

Take a = [1, 2, ..., n] and double any subset of its elements, each at most
once, to get b. Let k be the OR of a and m the XOR of b. Choose which elements
to double so that m >= 2k. Any valid choice is accepted.

Sample (n -> one valid choice):
  3  -> 1 0 1
  6  -> 0 1 1 0 0 1
  9  -> 0 1 1 1 0 1 0 0 1
  5  -> 0 1 1 1 0
  11 -> 0 0 1 0 1 1 0 1 1 0 1

Solution idea:
  With L = n.bit_length(), k = 2^L - 1, so 2k has exactly bits 1..L set, and
  setting all of them in m is enough. Doubling n alone sets the top bit L.
  Doubling x = 2^(i-1) flips exactly bits i - 1 and i of m. Walk i from L - 1
  down to 1 and double that x whenever bit i is 0. Each fix leaves the higher
  bits alone, so they stay set, and bit 0 doesn't matter. O(n).
"""
import sys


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


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        out.append(' '.join(map(str, solve(n))))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2283/problem/C)
        # Any valid choice is accepted, so check m >= 2k directly.
        for n in (3, 6, 9, 5, 11):
            d = solve(n)
            assert len(d) == n and set(d) <= {0, 1}
            k = m = 0
            for i, doubled in enumerate(d, start=1):
                k |= i
                m ^= i * (1 + doubled)
            assert m >= 2 * k
        print("2283c.py: all tests passed")
