"""
Codeforces 2283D - Black, Gray and White  (Educational Round 196)
https://codeforces.com/contest/2283/problem/D

A tree has n white vertices. Choose one k in 1..2n. For each i from 1 to n, if
vertex k - i exists and k - i != i, vertices i and k - i become black, and white
vertices on the path between them become gray. Maximise the number of black
vertices, then the number of gray vertices. Print any optimal k.

Sample (n; edges -> k):
  5; 1-2 1-3 3-4 4-5     -> 6
  6; 1-2 2-3 2-4 4-5 4-6 -> 7
  5; 5-1 1-3 3-2 2-4     -> 7
  5; 5-1 5-2 5-3 5-4     -> 5
  5; 3-4 4-1 1-2 2-5     -> 5

Solution idea:
  For even n, k = n + 1 pairs every vertex, so all n turn black. For odd n one
  vertex must stay non-black, and the only k values reaching n - 1 black leave
  out w = n (k = n), the middle vertex (k = n + 1) or w = 1 (k = n + 2). That w
  turns gray when some pair lies in different components of the tree without w.
  A leaf can't separate anything, so it is skipped. Otherwise label the
  components by DFS and look for a separated pair. If no candidate can turn
  gray, they are all equally good, so k = n. O(n) per candidate.
"""
import sys


def solve(edges: list[tuple[int, int]], n: int) -> int:
    def _dfs(label: int) -> None:
        stack = [label]
        while stack:
            u = stack.pop()
            for v in g[u]:
                if comp[v] == 0:
                    comp[v] = label
                    stack.append(v)

    if n % 2 == 0:
        return n + 1

    g = [[] for _ in range(n + 1)]
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)

    for k, w in ((n, n), (n + 1, (n + 1) // 2), (n + 2, 1)):
        if len(g[w]) == 1:
            continue

        comp = [0] * (n + 1)
        comp[w] = -1
        stack = g[w].copy()

        for v in stack:
            comp[v] = v
            _dfs(v)

        if any(comp[i] != comp[k - i]
               for i in range(max(1, k - n), (k + 1) // 2)):
            return k

    return n


def main(data: str) -> None:
    it = iter(data.split('\n'))
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        edges = []
        for _ in range(n - 1):
            u, v = map(int, next(it).split())
            edges.append((u, v))
        out.append(str(solve(edges, n)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples (codeforces.com/contest/2283/problem/D)
        assert solve([(1, 2), (1, 3), (3, 4), (4, 5)], 5) == 6
        assert solve([(1, 2), (2, 3), (2, 4), (4, 5), (4, 6)], 6) == 7
        assert solve([(5, 1), (1, 3), (3, 2), (2, 4)], 5) == 7
        assert solve([(5, 1), (5, 2), (5, 3), (5, 4)], 5) == 5
        assert solve([(3, 4), (4, 1), (1, 2), (2, 5)], 5) == 5
        print("2283d.py: all tests passed")
