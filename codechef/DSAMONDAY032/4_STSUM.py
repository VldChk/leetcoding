"""
CodeChef STSUM - Subtree Sum  (Monday Munch, DSA Challenge 032)
https://www.codechef.com/DSAMONDAY032/problems/STSUM

A tree with N nodes labelled 1..N is rooted at node 1. For every node print
the sum of the labels in its subtree. N <= 10^5.

Samples:
  N=7, edges 1-2 1-4 2-5 2-3 2-6 4-7 -> 28 16 3 11 5 6 7
  N=4, path 1-2-3-4                  -> 10 9 7 4
  N=1                                -> 1

Solution idea:
  BFS from the root builds the child lists layer by layer. Sums are then
  taken from the deepest layer up and memoised, so every child is already
  known and the recursion never goes deep. O(N log N) time (for sorting the
  labels), O(N) space.
"""
import io
import sys
from contextlib import redirect_stdout
from dataclasses import dataclass, field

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


def main(data: str) -> None:
    values = list(map(int, data.split()))
    n = values[0]
    if n == 1:
        print("1")
        return
    nodes = [(values[2 * i + 1], values[2 * i + 2]) for i in range(n - 1)]

    print(*solve(n, nodes))


if __name__ == '__main__':
    _data = '' if sys.stdin.isatty() else sys.stdin.read()
    if _data.strip():
        main(_data)
    else:
        # Official samples
        assert solve(7, [(1, 2), (1, 4), (2, 5), (2, 3), (2, 6), (4, 7)]) == [28, 16, 3, 11, 5, 6, 7]
        assert solve(4, [(1, 2), (2, 3), (3, 4)]) == [10, 9, 7, 4]
        # N=1 is answered by main() itself
        out = io.StringIO()
        with redirect_stdout(out):
            main("1\n")
        assert out.getvalue() == "1\n"
        print("4_STSUM.py: all tests passed")
