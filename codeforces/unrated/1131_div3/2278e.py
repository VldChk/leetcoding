"""
Codeforces 2278E - Swap and Negate  (Round 1131, Div. 3, virtual)
https://codeforces.com/contest/2278/problem/E

One operation picks adjacent elements and sets a[i] := -a[i+1] and
a[i+1] := -a[i] simultaneously. Print the largest possible sum of the array
after any number of operations.

Upsolve: Wrong Answer inside the virtual window, accepted in practice about 80
minutes after it closed.

Sample (a -> answer):
  [-3]                -> -3
  [1, -2, -3, 4]      -> 10
  [-10, 1, 0, 1, -10] -> 18
  [6, -7]             -> 1

Solution idea:
  An element's sign flips each time it moves one place, so its value times
  (-1)^position never changes. Let b[i] = a[i] * (-1)^i. Adjacent swaps reach
  every arrangement of b, and the final sum is b at even positions minus b at
  odd positions, so sort b descending, add the largest ceil(n / 2) values and
  subtract the rest. O(n log n) time.
"""
import sys


def solve(n: int, a: list[int]) -> int:
    if n == 1:
        return a[0]

    if all(x >= 0 for x in a):
        return sum(a)

    b = [a[i] * -1 if i % 2 == 1 else a[i] for i in range(n)]
    b.sort(reverse=True)

    total = sum(b[j] for j in range(n//2 + n % 2)) - sum(b[j] for j in range(n//2 + n % 2, n))
    return total


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        a = [int(x) for x in next(it).split()]
        out.append(str(solve(n, a)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2278/problem/E)
        assert solve(1, [-3]) == -3
        assert solve(4, [1, -2, -3, 4]) == 10
        assert solve(5, [-10, 1, 0, 1, -10]) == 18
        assert solve(2, [6, -7]) == 1
        print("2278e.py: all tests passed")
