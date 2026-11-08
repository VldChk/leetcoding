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


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        edges = []
        for _ in range(n - 1):
            u, v = map(int, input().strip().split())
            edges.append((u, v))
        print(solve(edges, n))