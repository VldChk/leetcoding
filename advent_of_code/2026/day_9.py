from enum import Enum

class CellType(Enum):
    EMPTY = "."
    BLOCKED = "#"
    HORIZONTAL_WIRE = "-"
    VERTICAL_WIRE = "|"
    F_SHAPE_CORNER = "F"
    L_SHAPE_CORNER = "L"
    SEVEN_SHAPE_CORNER = "7"
    J_SHAPE_CORNER = "J"


class WireBoardUtils:
    # Directions are (change in x, change in y).
    wire_connections = {
        CellType.HORIZONTAL_WIRE: ((-1, 0), (1, 0)),
        CellType.VERTICAL_WIRE: ((0, -1), (0, 1)),
        CellType.F_SHAPE_CORNER: ((0, 1), (1, 0)),
        CellType.L_SHAPE_CORNER: ((0, -1), (1, 0)),
        CellType.SEVEN_SHAPE_CORNER: ((0, 1), (-1, 0)),
        CellType.J_SHAPE_CORNER: ((0, -1), (-1, 0)),
    }
    def __init__(self) -> None:
        self.n = 0
        self.m = 0
        self.board = [[] for _ in range(self.n)]
        self.blocked = [[False for _ in range(self.m)] for _ in range(self.n)]

    def process_data(self, data: list[str]) -> None:
        if not data or not data[0]:
            raise ValueError("The board must not be empty.")
        if any(len(row) != len(data[0]) for row in data):
            raise ValueError("All rows must have the same length.")
        valid_cells = {cell_type.value for cell_type in CellType}
        if any(cell not in valid_cells for row in data for cell in row):
            raise ValueError("The board contains an invalid cell.")

        self.n = len(data)
        self.m = len(data[0])
        self.board = [list(s) for s in data]
        self.blocked = [
            [self.board[j][i] == "#" for i in range(self.m)]
            for j in range(self.n)
        ]

    def is_blocked(self, x: int, y: int) -> bool:
        if y < 0 or y >= self.n or x < 0 or x >= self.m or self.blocked[y][x]:
            return True
        return False

    def fill_the_cell(self, x: int, y: int) -> CellType:
        if self.is_blocked(x, y):
            return CellType.BLOCKED
        elif self.board[y][x] != ".":
            return self.cell_type(x, y)

        upper_neigbour_type = self.upper_neighbour(x, y)
        lower_neigbour_type = self.lower_neighbour(x, y)
        left_neigbour_type = self.left_neighbour(x, y)
        right_neigbour_type = self.right_neighbour(x, y)

        # True: must connect; False: cannot connect; None: not known yet.
        can_go_vertical_up = (
            None if upper_neigbour_type == CellType.EMPTY
            else upper_neigbour_type in [
                CellType.VERTICAL_WIRE,
                CellType.F_SHAPE_CORNER,
                CellType.SEVEN_SHAPE_CORNER,
            ]
        )
        can_go_vertical_down = (
            None if lower_neigbour_type == CellType.EMPTY
            else lower_neigbour_type in [
                CellType.VERTICAL_WIRE,
                CellType.L_SHAPE_CORNER,
                CellType.J_SHAPE_CORNER,
            ]
        )
        can_go_horizontal_left = (
            None if left_neigbour_type == CellType.EMPTY
            else left_neigbour_type in [
                CellType.HORIZONTAL_WIRE,
                CellType.F_SHAPE_CORNER,
                CellType.L_SHAPE_CORNER,
            ]
        )
        can_go_horizontal_right = (
            None if right_neigbour_type == CellType.EMPTY
            else right_neigbour_type in [
                CellType.HORIZONTAL_WIRE,
                CellType.SEVEN_SHAPE_CORNER,
                CellType.J_SHAPE_CORNER,
            ]
        )

        directions = [
            can_go_vertical_up,
            can_go_vertical_down,
            can_go_horizontal_left,
            can_go_horizontal_right,
        ]
        required_count = sum(direction is True for direction in directions)
        possible_count = sum(direction is not False for direction in directions)

        if required_count > 2 or possible_count < 2:
            raise ValueError(f"Inconsistent connections at x={x}, y={y}.")

        if required_count == 2:
            # Two neighbours already connect to this cell.
            can_go_vertical_up = can_go_vertical_up is True
            can_go_vertical_down = can_go_vertical_down is True
            can_go_horizontal_left = can_go_horizontal_left is True
            can_go_horizontal_right = can_go_horizontal_right is True
        elif possible_count == 2:
            # Only two directions remain possible, so both must be used.
            can_go_vertical_up = can_go_vertical_up is not False
            can_go_vertical_down = can_go_vertical_down is not False
            can_go_horizontal_left = can_go_horizontal_left is not False
            can_go_horizontal_right = can_go_horizontal_right is not False
        else:
            return CellType.EMPTY

        if can_go_vertical_up and can_go_vertical_down:
            self.board[y][x] = "|"
            return CellType.VERTICAL_WIRE
        elif can_go_horizontal_left and can_go_horizontal_right:
            self.board[y][x] = "-"
            return CellType.HORIZONTAL_WIRE
        elif can_go_vertical_up and can_go_horizontal_left:
            self.board[y][x] = "J"
            return CellType.J_SHAPE_CORNER
        elif can_go_vertical_up and can_go_horizontal_right:
            self.board[y][x] = "L"
            return CellType.L_SHAPE_CORNER
        elif can_go_vertical_down and can_go_horizontal_right:
            self.board[y][x] = "F"
            return CellType.F_SHAPE_CORNER
        elif can_go_vertical_down and can_go_horizontal_left:
            self.board[y][x] = "7"
            return CellType.SEVEN_SHAPE_CORNER

        raise AssertionError("Exactly two directions should have been selected.")

    def cell_type(self, x: int, y: int) -> CellType:
        if self.is_blocked(x, y):
            return CellType.BLOCKED
        return CellType(self.board[y][x])

    def upper_neighbour(self, x: int, y: int) -> CellType:
        if y - 1 < 0:
            return CellType.BLOCKED
        return self.cell_type(x, y - 1)

    def lower_neighbour(self, x: int, y: int) -> CellType:
        if y + 1 >= self.n:
            return CellType.BLOCKED
        return self.cell_type(x, y + 1)

    def left_neighbour(self, x: int, y: int) -> CellType:
        if x - 1 < 0:
            return CellType.BLOCKED
        return self.cell_type(x - 1, y)

    def right_neighbour(self, x: int, y: int) -> CellType:
        if x + 1 >= self.m:
            return CellType.BLOCKED
        return self.cell_type(x + 1, y)

    def fill_the_board(self) -> None:
        while True:
            filled_count = 0
            for y in range(self.n):
                for x in range(self.m):
                    if self.cell_type(x, y) == CellType.EMPTY:
                        if self.fill_the_cell(x, y) != CellType.EMPTY:
                            filled_count += 1
            if filled_count == 0:
                return

    def possible_cell_types(self, x: int, y: int) -> list[CellType]:
        cell_type = self.cell_type(x, y)
        if cell_type == CellType.BLOCKED:
            return []

        if cell_type == CellType.EMPTY:
            candidate_types = list(self.wire_connections)
        else:
            candidate_types = [cell_type]

        possible_types = []
        for candidate_type in candidate_types:
            connections = self.wire_connections[candidate_type]
            for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
                neighbour_type = self.cell_type(x + dx, y + dy)
                if neighbour_type == CellType.EMPTY:
                    continue

                connects_to_neighbour = (dx, dy) in connections
                neighbour_connects_back = (-dx, -dy) in self.wire_connections.get(
                    neighbour_type, ()
                )
                if connects_to_neighbour != neighbour_connects_back:
                    break
            else:
                possible_types.append(candidate_type)

        return possible_types

    def can_form_single_circuit(
        self,
        possible_types: dict[tuple[int, int], list[CellType]],
    ) -> bool:
        if not possible_types or any(not types for types in possible_types.values()):
            return False

        possible_connections = {}
        for cell, types in possible_types.items():
            possible_connections[cell] = {
                direction
                for cell_type in types
                for direction in self.wire_connections[cell_type]
            }

        neighbours = {}
        for (x, y), connections in possible_connections.items():
            neighbours[(x, y)] = []
            for dx, dy in connections:
                neighbour = (x + dx, y + dy)
                if (-dx, -dy) in possible_connections.get(neighbour, set()):
                    neighbours[(x, y)].append(neighbour)

            # Every trace needs two mutually possible incident edges.
            if len(neighbours[(x, y)]) < 2:
                return False

        first_cell = next(iter(neighbours))
        visited = {first_cell}
        pending = [first_cell]
        while pending:
            cell = pending.pop()
            for neighbour in neighbours[cell]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    pending.append(neighbour)

        # A premature closed loop also fails this check: it has no
        # possible connection to any of the remaining trace cells.
        return len(visited) == len(neighbours)

    def fill_the_board_completely(self) -> bool:
        original_board = [row[:] for row in self.board]

        try:
            self.fill_the_board()
        except ValueError:
            self.board = original_board
            return False

        possible_types = {}
        best_x = -1
        best_y = -1
        best_types = []

        for y in range(self.n):
            for x in range(self.m):
                if self.is_blocked(x, y):
                    continue

                candidate_types = self.possible_cell_types(x, y)
                if not candidate_types:
                    self.board = original_board
                    return False

                possible_types[(x, y)] = candidate_types
                if self.cell_type(x, y) == CellType.EMPTY:
                    if best_x == -1 or len(candidate_types) < len(best_types):
                        best_x = x
                        best_y = y
                        best_types = candidate_types

        if not self.can_form_single_circuit(possible_types):
            self.board = original_board
            return False

        if best_x == -1:
            return True

        board_after_deductions = [row[:] for row in self.board]
        for cell_type in best_types:
            self.board = [row[:] for row in board_after_deductions]
            self.board[best_y][best_x] = cell_type.value
            if self.fill_the_board_completely():
                return True

        self.board = original_board
        return False

    def calculate_print_time(self) -> int:
        base_print_times = {
            CellType.VERTICAL_WIRE: 2,
            CellType.HORIZONTAL_WIRE: 3,
            CellType.F_SHAPE_CORNER: 5,
            CellType.SEVEN_SHAPE_CORNER: 7,
            CellType.L_SHAPE_CORNER: 11,
            CellType.J_SHAPE_CORNER: 13,
        }
        total_print_time = 0
        for y in range(self.n):
            for x in range(self.m):
                cell_type = self.cell_type(x, y)
                if cell_type not in base_print_times:
                    continue
                position_factor = 1 + y + 1000 * x
                total_print_time += base_print_times[cell_type] * position_factor
        return total_print_time


if __name__ == "__main__":
    with open("day9.input", "r") as f:
        data = [x.strip() for x in f.read().strip().split("\n")]

    wireboard_utils = WireBoardUtils()
    wireboard_utils.process_data(data)
    # part one
    wireboard_utils.fill_the_board()
    for row in wireboard_utils.board:
        print("".join(row))

    part_one = wireboard_utils.calculate_print_time()
    print(part_one)

    # part two: fill the board completely with a single-circuit repair
    if not wireboard_utils.fill_the_board_completely():
        raise ValueError("The board has no single-circuit repair.")
    for row in wireboard_utils.board:
        print("".join(row))

    part_two = wireboard_utils.calculate_print_time()
    print(part_two)

    with open("day9.output", "w") as f:
        f.write(str(part_one))
        f.write("\n" + str(part_two))