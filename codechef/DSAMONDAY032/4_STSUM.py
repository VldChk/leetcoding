from dataclasses import dataclass, field
from functools import cache

@dataclass(slots=True)
class TreeNode:
    value: int
    descendants: list['TreeNode'] = field(default_factory=list)


def solve(n: int, nodes: list[tuple[int, int]]) -> list[int]:
    all_nodes = sorted(list({x for node in nodes for x in node}))
    candidates: dict[int, list[int]] = {}
    processed_nodes = {1: TreeNode(1)}

    for node in nodes:
        x, y = sorted(node)
        if x not in candidates:
            candidates[x] = []
        if y not in candidates:
            candidates[y] = []
        candidates[x].append(y)
        candidates[y].append(x)
    queue: list[int] = [1]

    layers = [[1]]

    while queue:
        layer = []
        while queue:
            current = queue.pop()
            if current not in processed_nodes:
                processed_nodes[current] = TreeNode(current)
            for neighbor in candidates[current]:
                if neighbor not in processed_nodes:
                    processed_nodes[neighbor] = TreeNode(neighbor)
                    processed_nodes[current].descendants.append(processed_nodes[neighbor])
                    layer.append(neighbor)
        queue.extend(layer)
        if layer:
            layers.append(layer)

    stsum_map = {}

    def _sum_descendants(node: TreeNode) -> int:
        if node.value in stsum_map:
            return stsum_map[node.value]
        if not node.descendants:
            stsum_map[node.value] = node.value
            return node.value
        total = node.value + sum(_sum_descendants(child) for child in node.descendants)
        stsum_map[node.value] = total
        return total

    for layer in reversed(layers):
        for node_id in layer:
            node = processed_nodes[node_id]
            _sum_descendants(node)

    return [stsum_map[node] for node in all_nodes]


def main() -> None:
    n = int(input().strip())
    if n == 1:
        print("1")
        return
    nodes = []
    for _ in range(n-1):
        nodes.append(tuple(map(int, input().strip().split())))

    print(*solve(n, nodes))


if __name__ == '__main__':
    main()