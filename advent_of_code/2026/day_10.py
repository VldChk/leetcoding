from itertools import combinations
from math import inf
from collections import deque
from array import array

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

class Block:
    def __init__(self, data: list[str]):
        self.block = self.process_data(data)
        self.blocked = [[True for ch in row if ch == '#'] for row in self.block]

    def process_data(self, data: list[str]) -> list[list[str]]:
        # placeholder
        return [list(x) for x in data if x]

    def get_robot_coordinates(self) -> list[tuple[int, int]]:
        coordinates = []
        for i, row in enumerate(self.block):
            for j, ch in enumerate(row):
                if ch == "@":
                    coordinates.append((i, j))
        return coordinates

    def get_crystal_coordinates(self) -> list[tuple[int, int]]:
        coordinates = []
        for i, row in enumerate(self.block):
            for j, ch in enumerate(row):
                if ch == "S":
                    coordinates.append((i, j))
        return coordinates


def get_shortest_distance(block: Block, robot: tuple[int, int]) -> int:
    rows, cols = len(block.block), len(block.block[0])
    visited = set()
    queue = [robot]
    iters = 0
    while queue:
        next_queue = []
        while queue:
            i, j = queue.pop()
            if (i, j) in visited:
                continue
            visited.add((i, j))
            if block.block[i][j] == "S":
                print(f"Found shelter at {(i, j)} after {iters} iterations")
                return iters
            for ni, nj in [(i-1,j),(i+1,j),(i,j-1),(i,j+1)]:
                if 0 <= ni < rows and 0 <= nj < cols and (ni, nj) not in visited and not block.block[ni][nj] == '#':
                    next_queue.append((ni, nj))
        queue.extend(next_queue)
        iters += 1
    return -1


def solve_part_one(blocks: list[Block]) -> int:
    res = 1
    for block in blocks:
        t = 0
        robot_coords = block.get_robot_coordinates()
        for robot in robot_coords:
            dist = get_shortest_distance(block, robot)
            if dist == -1:
                return -1
            t += dist
        print(f"Total distance for block: {t}")
        res *= t
    return res


def dp_all_simultenuosly(
    block: Block, coords: list[tuple[int, int]]
) -> int | float:

    if not coords:
        return 0

    if len(coords) == 1:
        dist = get_shortest_distance(block, coords[0])
        return dist if dist != -1 else inf

    tiles = {
        (i, j)
        for i, row in enumerate(block.block)
        for j, ch in enumerate(row)
        if ch != '#'
    }

    shelters = set(block.get_crystal_coordinates())

    moves = {}

    for i, j in tiles:
        moves[i, j] = tuple(
            (i + di, j + dj)
            if (i + di, j + dj) in tiles
            else (i, j)
            for di, dj in DIRECTIONS
        )

    robot_moves = []
    robot_reverse = []
    robot_shelters = []

    occupied_regions = set()

    # Find all accessible positions for each robot.
    for robot in coords:
        if robot in occupied_regions:
            raise ValueError("Robots share a compartment")

        positions = [robot]
        ids = {robot: 0}

        for p in positions:
            for q in moves[p]:
                if q not in ids:
                    ids[q] = len(positions)
                    positions.append(q)

        occupied_regions.update(positions)

        targets = [
            ids[p]
            for p in positions
            if p in shelters
        ]

        if not targets:
            return inf

        # Replace coordinates with integer IDs.
        forward = [
            tuple(ids[q] for q in moves[p])
            for p in positions
        ]

        reverse = [
            [[] for _ in DIRECTIONS]
            for _ in positions
        ]

        for p, neighbours in enumerate(forward):
            for d, q in enumerate(neighbours):
                reverse[q][d].append(p)

        robot_moves.append(forward)
        robot_reverse.append(reverse)
        robot_shelters.append(targets)

    start = (0,) * len(coords)

    pair_tables = []
    n_pairs = len(coords) * (len(coords) - 1) // 2

    for idx, (i, j) in enumerate(
        combinations(range(len(coords)), 2), 1
    ):
        width = len(robot_moves[j])
        size = len(robot_moves[i]) * width

        table = array('i', [-1]) * size
        queue = deque()

        for a in robot_shelters[i]:
            for b in robot_shelters[j]:
                key = a * width + b
                table[key] = 0
                queue.append(key)

        reverse_a = robot_reverse[i]
        reverse_b = robot_reverse[j]

        expanded = 0

        while queue:
            key = queue.popleft()
            expanded += 1

            if len(coords) == 2 and key == 0:
                return table[0]

            a, b = divmod(key, width)
            nd = table[key] + 1

            for d in range(4):
                for pa in reverse_a[a][d]:
                    base = pa * width

                    for pb in reverse_b[b][d]:
                        prev = base + pb

                        if table[prev] == -1:
                            table[prev] = nd
                            queue.append(prev)

        if table[0] == -1:
            return inf

        pair_tables.append((i, j, width, table))

    def heuristic(state: tuple[int, ...]) -> int | float:
        h = 0

        for i, j, width, table in pair_tables:
            dist = table[state[i] * width + state[j]]

            if dist == -1:
                return inf

            if dist > h:
                h = dist

        return h

    limit = heuristic(start)
    total_calls = 0

    # Iterative deepening DP.
    while True:
        best_remaining = {}
        next_limit = inf

        calls = 0
        revisited = 0
        pruned = 0

        def _dp(state: tuple[int, ...], remaining: float) -> bool:
            nonlocal next_limit, calls, revisited, pruned

            calls += 1

            if best_remaining.get(state, -1) >= remaining:
                revisited += 1
                return False

            best_remaining[state] = remaining

            h = heuristic(state)

            if h == inf:
                pruned += 1
                return False

            if h > remaining:
                pruned += 1

                next_limit = min(
                    next_limit,
                    limit - remaining + h
                )

                return False

            if h == 0:
                return True

            for d in range(4):
                next_state = tuple(
                    robot_moves[i][p][d]
                    for i, p in enumerate(state)
                )

                if next_state == state:
                    continue

                if _dp(next_state, remaining - 1):
                    return True

            return False

        found = _dp(start, limit)
        total_calls += calls

        if found:

            return limit

        if next_limit == inf:
            return inf

        limit = next_limit


def solve_part_two(blocks: list[Block]) -> int:
    res = 1

    for idx, block in enumerate(blocks, 1):
        coords = block.get_robot_coordinates()

        dist = dp_all_simultenuosly(block, coords)

        if dist == inf:
            return -1

        res *= int(dist)

    return res


if __name__ == "__main__":
    with open("day10.input", "r") as f:
        blocks = [[x.strip() for x in block.split("\n")] for block in f.read().strip().split("\n\n")]

    blocks = [Block(block) for block in blocks]
    part_one_result = solve_part_one(blocks)
    # print(part_one_result)
    part_two_result = solve_part_two(blocks)
    # print(part_two_result)
    with open("day10.output", "w") as f:
        f.write(f"{part_one_result}\n")
        f.write(f"{part_two_result}\n")