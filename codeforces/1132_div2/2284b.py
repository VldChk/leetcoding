"""
Codeforces 2284B - Introduction to the Niche Internet  (Round 1132, Div. 2)
https://codeforces.com/contest/2284/problem/B

Donation m is very pleasant if a_m * (m - 1) >= a_1 + ... + a_{m-1}, that is,
it is at least the average of all earlier donations. The first is always very
pleasant. Order the n donations so that exactly k are very pleasant, or print
NO. Any valid order is accepted.

Sample (k; a -> one valid order):
  1; [1 2 3]      -> YES 3 2 1
  1; [5 5 5]      -> NO
  2; [-1 -2 -3]   -> YES -1 -3 -2
  3; [0 0 10 -10] -> YES 10 -10 0 0

Solution idea:
  Send the k largest donations in increasing order: each is at least every
  earlier one, so all k are pleasant. Then send the rest in decreasing order:
  each is at most every earlier one and strictly below the maximum, so it falls
  under the average and is not pleasant. This fails only when a leftover equals
  the maximum, and every copy of the maximum is pleasant wherever it appears,
  so more than k copies really does mean NO. O(n log n).
"""
import sys


def solve(a: list[int], k: int, n: int) -> tuple[str, list[int] | None]:
    a.sort()
    offset = n-k
    pleasant = a[offset:]
    others = a[:offset]
    others.sort(reverse=True)

    mx = pleasant[-1]

    if others and mx == others[0]:
        return ("NO", None)
    pleasant.extend(others)
    return ("YES", pleasant)


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n, k = (int(x) for x in next(it).split())
        a = [int(x) for x in next(it).split()]
        answer, array = solve(a, k, n)
        out.append(answer)
        if array:
            out.append(' '.join(map(str, array)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2284/problem/B)
        # Any valid order is accepted, so count the pleasant donations directly.
        samples = (([1, 2, 3], 1, "YES"), ([5, 5, 5], 1, "NO"),
                   ([-1, -2, -3], 2, "YES"), ([0, 0, 10, -10], 3, "YES"))
        for a, k, expected in samples:
            answer, order = solve(a.copy(), k, len(a))
            assert answer == expected
            if order is not None:
                assert sorted(order) == sorted(a)
                pleasant = total = 0
                for m, value in enumerate(order):
                    pleasant += value * m >= total
                    total += value
                assert pleasant == k
        print("2284b.py: all tests passed")
