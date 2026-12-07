def solve(n: int, s_x: int, s_y: int, e_x: int, e_y: int, b_x: int, b_y: int) -> int:
    seen = set()
    def _bfs(queue: list[tuple[int, int]]) -> None:
        layer = []
        while queue:
            x, y = queue.pop()
            if (x, y) in seen:
                continue
            seen.add((x, y))

            if (x, y) == (e_x, e_y):
                queue.clear()
                return

            if x-1 > 0 and (x-1, y) != (b_x, b_y) and (x-1, y) not in layer and (x-1, y) not in seen:
                layer.append((x-1, y))
            if x+1 <= n and (x+1, y) != (b_x, b_y) and (x+1, y) not in layer and (x+1, y) not in seen:
                layer.append((x+1, y))
            if y-1 > 0 and (x, y-1) != (b_x, b_y) and (x, y-1) not in layer and (x, y-1) not in seen:
                layer.append((x, y-1))
            if y+1 <= n and (x, y+1) != (b_x, b_y) and (x, y+1) not in layer and (x, y+1) not in seen:
                layer.append((x, y+1))
        # print(layer)
        queue.extend(layer)

    queue = [(s_x, s_y)]
    res = 0
    while queue:
        _bfs(queue)
        res += 1
    return res - 1


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, s_x, s_y, e_x, e_y, b_x, b_y = map(int, input().strip().split(' '))
        print(solve(n, s_x, s_y, e_x, e_y, b_x, b_y))