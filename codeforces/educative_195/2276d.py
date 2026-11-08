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



if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, m = (int(x) for x in input().strip().split())
        edges = []
        for _ in range(m):
            u, v = (int(x) for x in input().strip().split())
            edges.append((u, v))
        print(solve(n, m, edges))