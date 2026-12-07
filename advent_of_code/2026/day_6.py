from dataclasses import dataclass, field


@dataclass(slots=True)
class Node:
    value: int
    connections: list["Node"] = field(default_factory=list)

    @property
    def degree(self) -> int:
        return len(self.connections)

    def __hash__(self) -> int:
        return hash(self.value)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Node):
            return False
        return self.value == other.value

    def __repr__(self) -> str:
        return f"Node({self.value})"


def process_input(data: list[str]) -> dict[int, Node]:
    nodes = {}
    for line in data:
        node, connections = line.split("-")
        node = int(node)
        connections = [int(x) for x in connections.split(",")]
        if node not in nodes:
            nodes[node] = Node(value=node)
        for conn in connections:
            if conn not in nodes:
                nodes[conn] = Node(value=conn)
            nodes[node].connections.append(nodes[conn])
            nodes[conn].connections.append(nodes[node])
    return nodes


def _compute_borders(corner: Node) -> tuple[list[list[Node]], list[Node]]:
    borders = [[], []]
    one_direction = corner.connections[0]
    second_direction = corner.connections[1]

    while one_direction or second_direction:
        borders[0].append(one_direction)
        borders[1].append(second_direction)

        candidates_one = [
            i
            for i in one_direction.connections
            if i.degree == 3 and i != one_direction and i not in borders[0]
        ]
        candidates_second = [
            i
            for i in second_direction.connections
            if i.degree == 3 and i != second_direction and i not in borders[1]
        ]

        if not candidates_one or not candidates_second:
            corner_one = [i for i in one_direction.connections if i.degree == 2 and i != corner]
            corner_two = [i for i in second_direction.connections if i.degree == 2 and i != corner]
            return borders, [corner_one[0], corner_two[0]]
        else:
            one_direction = candidates_one[0]
            second_direction = candidates_second[0]
    # so pyrefly does not cry
    return borders, []


def compute_borders(nodes: dict[int, Node]) -> tuple[list[list[Node]], list[Node]]:
    corners = [node for node in nodes.values() if node.degree == 2]
    borders = []

    corner = corners.pop()

    corner_borders, corners_to_remove = _compute_borders(corner)
    for corner_to_remove in corners_to_remove:
        corners.remove(corner_to_remove)

    borders.extend(corner_borders)

    corner = corners.pop()
    corner_borders, _ = _compute_borders(corner)
    borders.extend(corner_borders)
    corners = [node for node in nodes.values() if node.degree == 2]

    return borders, corners


def solve_part_one_find_centric_node(nodes: dict[int, Node]) -> Node:
    # First let's build square borders and find middle of each side
    borders, _ = compute_borders(nodes)

    # print(f"Borders: {borders}")
    # print(f"Length of borders: {[len(b) for b in borders]}")

    middle_nodes = [b[len(b) // 2] for b in borders if b]
    # print(f"Middle nodes: {middle_nodes}")

    nodes_to_ignore = set()

    candidates = []

    for node in middle_nodes:
        for neighbor in node.connections:
            if neighbor.degree == 3:
                nodes_to_ignore.add(neighbor)
            else:
                candidates.append(neighbor)

    middle_nodes = candidates.copy()

    while len(set(middle_nodes)) > 1:
        candidates = []
        for node in middle_nodes:
            for neighbor in node.connections:
                if any(n in nodes_to_ignore for n in neighbor.connections):
                    nodes_to_ignore.add(neighbor)
                else:
                    candidates.append(neighbor)
            nodes_to_ignore.add(node)

        middle_nodes = candidates.copy()

    # print(f"Final middle nodes: {middle_nodes}")

    return middle_nodes[0]  # Assuming we want the first middle node as the centric node


def _coordinates_from_bottom_row(bottom_row: list[Node]) -> dict[int, tuple[int, int]]:
    coordinates = {}
    row = bottom_row
    y = 0
    while row:
        for x, node in enumerate(row):
            coordinates[node.value] = (x, y)

        # Now we know the whole row. The only neighbor still missing is one row up.
        next_row = []
        for node in row:
            for neighbor in node.connections:
                if neighbor.value not in coordinates:
                    next_row.append(neighbor)
        row = next_row
        y += 1
    return coordinates


def part_two(
    nodes: dict[int, Node],
    target: int = 2026,
    known_coordinates: dict[int, tuple[int, int]] | None = None,
) -> tuple[int, int]:
    if known_coordinates is None:
        known_coordinates = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    corners = [node for node in nodes.values() if node.degree == 2]
    for corner in corners:
        # Let's assume this corner is our (0, 0). Either border could go to the right.
        borders, end_corners = _compute_borders(corner)
        for border, end_corner in zip(borders, end_corners):
            bottom_row = [corner, *border, end_corner]
            coordinates = _coordinates_from_bottom_row(bottom_row)

            # Light 1 gives us a possible offset. Does it also work for lights 2 and 3?
            x, y = coordinates[1]
            known_x, known_y = known_coordinates[1]
            offset_x = known_x - x
            offset_y = known_y - y

            matches = True
            for light in (2, 3):
                x, y = coordinates[light]
                if (x + offset_x, y + offset_y) != known_coordinates[light]:
                    matches = False
                    break

            if matches:
                x, y = coordinates[target]
                return x + offset_x, y + offset_y

    raise ValueError("No corner and bottom edge matched all three lights")


if __name__ == "__main__":
    with open("day6.input", "r") as f:
        data = [x.strip() for x in f.read().strip().split("\n")]
    nodes = process_input(data)

    print(f"Count of nodes: {len(nodes)}")

    print(f"Maximum ID of nodes: {max(nodes.keys())}")

    # Nodes produce fully connected square grid
    # In my test input I see the following data:
    # Four nodes with degree of 2 are corners of the sqaure
    # 156 nodes with degree 3 are the borders of the squa
    # and 1521 internal nodes have degree 4
    # 1681 total nodes in the grid, which matches 41x41 square grid (41*41 = 1681)

    print(f"Count of nodes with degree 1: {sum(1 for node in nodes.values() if node.degree == 1)}")
    print(f"Count of nodes with degree 2: {sum(1 for node in nodes.values() if node.degree == 2)}")
    print(f"Count of nodes with degree 3: {sum(1 for node in nodes.values() if node.degree == 3)}")
    print(f"Count of nodes with degree 4: {sum(1 for node in nodes.values() if node.degree == 4)}")

    centric_node = solve_part_one_find_centric_node(nodes)

    # For the second part we first need to detect orientation
    # For this we run multiple scans, bruteforcing each possible corner as bottom left (0,0)
    # Plus we have for each corder two possible orientations to consider
    # We compute coordinates of Node(1), Node(2), Node(3), then we compute offset and we verify if it matches known coordinates
    # Once we find a matching corner and orientation, we can determine the coordinates of the target light
    x, y = part_two(nodes)
    print(f"Coordinates of light 2026: {x},{y}")

    with open("day6.output", "w") as f:
        f.write(f"centric node: {centric_node}\n")
        f.write(f"Coordinates of light 2026: {x},{y}\n")
