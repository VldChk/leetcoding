from collections.abc import Callable
from functools import partial


def append(s: int, suffix: int) -> int:
    if s == 0:
        return suffix
    else:
        return s * 10 + suffix


def transform_to_oct(n: int) -> int:
    return int(oct(n)[2:])


def backspace(s: int) -> int:
    if s < 10:
        return 0
    else:
        return s // 10

    
def replace(s: int, old: str, new: str) -> int:
    return int(str(s).replace(old, new))


def divide(s: int, divisor: int) -> int:
    return s // divisor


def multiply(s: int, factor: int) -> int:
    return s * factor


def make_command(token: str) -> Callable[[int], int]:
    if token == "bksp":
        return backspace
    if token == "oct":
        return transform_to_oct
    if token.startswith("*"):
        return partial(multiply, factor=int(token[1:]))
    if token.startswith("/"):
        return partial(divide, divisor=int(token[1:]))
    if "->" in token:
        old, new = token.split("->", 1)
        return partial(replace, old=old, new=new)
    if token.isdecimal():
        return partial(append, suffix=int(token))
    raise ValueError(f"Unknown command token: {token}")


def solve_part_one(commands: list[Callable[[int], int]]) -> int:
    mem = set()
    def _dfs(current: int, layer: int) -> int:
        res = 0
        for command in commands:
            tick = command(current)
            if layer == 1 and tick == 0:
                continue
            if tick not in mem:
                res += tick
                mem.add(tick)
            if layer < 3:
                res += _dfs(tick, layer + 1) 
        return res
        
    return _dfs(0, 1)


def solve_part_two(commands: list[Callable[[int], int]]) -> int:
    seen = set()
    queue = [0]

    def _bfs() -> None:
        layer = []
        while queue:
            current = queue.pop(0)
            if current in seen:
                continue
            seen.add(current)
            for command in commands:
                tick = command(current)
                if tick == 0 or tick > 9999:
                    continue
                layer.append(tick)
        queue.extend(layer)
        
    while queue:
        _bfs()
    return sum(seen)


if __name__ == '__main__':
    with open('day5.input', 'r') as f:
        line = f.readline().strip()
        commands = [make_command(word[1:-1]) for word in line.split()]
    part_one = solve_part_one(commands)
    part_two = solve_part_two(commands)
    with open('day5.output', 'w') as f:
        f.write(f"{part_one}\n")
        f.write(f"{part_two}\n")

