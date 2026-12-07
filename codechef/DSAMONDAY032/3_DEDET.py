"""
CodeChef DEDET - Delivery Detour  (Monday Munch, DSA Challenge 032)
https://www.codechef.com/DSAMONDAY032/problems/DEDET

On an n x n grid a rider goes from (sx, sy) to (ex, ey), one orthogonal step
per move, never entering the closed block (bx, by). The three blocks are
distinct and a route always exists. Print the minimum number of moves.
T <= 1000, 2 <= n <= 20.

Samples (n sx sy ex ey bx by -> moves):
  4 2 1 2 4 2 3 -> 5
  3 1 1 3 3 2 2 -> 4
  5 1 3 5 3 3 3 -> 6

Solution idea:
  BFS one layer per call, never stepping onto the closed block, counting
  layers until the destination comes up. The next layer is a list, so the
  "already queued" check is linear in its length: O(n^3) per test at worst,
  which is fine for n <= 20.
"""
import sys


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
        queue.extend(layer)

    queue = [(s_x, s_y)]
    res = 0
    while queue:
        _bfs(queue)
        res += 1
    return res - 1


def main(data: str) -> None:
    values = [line.split() for line in data.split('\n')]
    for row in values[1:int(values[0][0]) + 1]:
        print(solve(*map(int, row)))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        assert solve(4, 2, 1, 2, 4, 2, 3) == 5
        assert solve(3, 1, 1, 3, 3, 2, 2) == 4
        assert solve(5, 1, 3, 5, 3, 3, 3) == 6
        print("3_DEDET.py: all tests passed")
