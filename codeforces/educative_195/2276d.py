"""
Codeforces 2276D - Caveman  (Educational Round 195)  [rating 1400]
https://codeforces.com/contest/2276/problem/D

Colour each vertex of an undirected graph red or blue so that every vertex has
a neighbour of the opposite colour. Report the number of valid colourings as
1, 2, Many (more than 2), or Brain Melt when there are none.

Sample (n; edges -> answer):
  3; 1-2         -> Brain Melt
  3; 1-2 1-3     -> 2
  3; 1-2 2-3 1-3 -> Many
  4; 1-2 2-3 3-4 -> Many

Solution idea:
  An isolated vertex has no neighbour at all, which means Brain Melt. Otherwise
  a valid colouring exists, because 2-colouring a spanning forest works, and
  swapping every colour gives a different one, so the count is at least 2 and
  never 1. A star has exactly 2, since every leaf must oppose the centre. Any
  other graph has room for more, so it is Many. Only vertex degrees are needed.
  O(n + m).
"""
import sys


def solve(n: int, m: int, edges: list) -> str:
    has_neighbours = [0] * (n + 1)

    for u, v in edges:
        has_neighbours[u] += 1
        has_neighbours[v] += 1

    if any(i == 0 for i in has_neighbours[1:]):
        return "Brain Melt"
    elif any(i == n-1 for i in has_neighbours[1:]) and m == n-1:
        return "2"
    else:
        return "Many"


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n, m = (int(x) for x in next(it).split())
        edges = []
        for _ in range(m):
            u, v = (int(x) for x in next(it).split())
            edges.append((u, v))
        out.append(solve(n, m, edges))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2276/problem/D)
        assert solve(3, 1, [(1, 2)]) == "Brain Melt"
        assert solve(3, 2, [(1, 2), (1, 3)]) == "2"
        assert solve(3, 3, [(1, 2), (2, 3), (1, 3)]) == "Many"
        assert solve(4, 3, [(1, 2), (2, 3), (3, 4)]) == "Many"
        print("2276d.py: all tests passed")
