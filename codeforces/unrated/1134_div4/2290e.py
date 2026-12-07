"""
Codeforces 2290E - Avalanche  (Round 1134, Div. 4, virtual)
https://codeforces.com/contest/2290/problem/E

Alice and Bob alternate, Alice first. A move removes one stone from a
non-empty pile i and adds one stone to each of the (up to) k piles just left
of it. Whoever cannot move loses. Who wins? n <= 2*10^5, a[i] <= 10^9.

Samples (k, a -> winner):
  1, [1, 1]          -> Alice
  2, [0, 0, 1]       -> Bob
  1, [0, 0, 1, 0]    -> Alice
  2, [1, 2, 3, 4, 5] -> Alice
  1, [2, 5, 2]       -> Bob

Solution idea:
  Mark every (k+1)-th pile, starting with the first. Every move changes the
  parity of exactly one marked pile, and the final position has them all
  empty. So Alice wins exactly when the marked piles hold an odd total.
  O(n/k) time, O(1) space.
"""
import sys


def solve(n: int, k: int, a: list) -> str:
    is_alice_move = True

    for i in range(0, n, k + 1):
        if a[i] % 2:
            is_alice_move = not is_alice_move

    return "Bob" if is_alice_move else "Alice"


def main(data: str) -> None:
    it = iter(data.split())
    for _ in range(int(next(it))):
        n, k = int(next(it)), int(next(it))
        print(solve(n, k, [int(next(it)) for _ in range(n)]))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        for k, a, want in ((1, [1, 1], "Alice"), (2, [0, 0, 1], "Bob"), (1, [0, 0, 1, 0], "Alice"),
                           (2, [1, 2, 3, 4, 5], "Alice"), (1, [2, 5, 2], "Bob")):
            assert solve(len(a), k, a) == want
        print("2290e.py: all tests passed")
