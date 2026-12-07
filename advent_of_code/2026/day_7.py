from __future__ import annotations

from dataclasses import dataclass
from math import sqrt
from sympy import Matrix, Rational, linsolve, symbols


@dataclass(slots=True)
class Location:
    label: str
    x: float
    y: float


class LocationUtils:
    def __init__(self):
        self.known_locations = {}
        self.known_offsets = {}
        self.known_betweens = {}
        self.duplicate_pairs = {}
        self.symbolic_vars = {}
        self.equations = []

    def store_symbol(self, label: str) -> None:
        if label not in self.symbolic_vars:
            symbol = Matrix(symbols(f"{label}_x {label}_y"))
            self.symbolic_vars[label] = symbol

    def process_raw_data(self, raw_data: list[str]) -> None:
        for line in raw_data:
            if "is at" in line:
                parts = line.split(" is at ")
                label = parts[0].strip()
                coords = parts[1].split(",")
                x = float(coords[0].strip())
                y = float(coords[1].strip())
                self.known_locations[label] = Location(label=label, x=x, y=y)
                self.store_symbol(label)

                coordinates = Matrix([Rational(coords[0].strip()), Rational(coords[1].strip())])
                equation = self.symbolic_vars[label] - coordinates
                self.equations.extend(equation)

            elif "from" in line:
                parts = line.split(" from ")
                prefix = parts[0].strip().split(" is ")
                label = prefix[0].strip()
                offset_parts = prefix[1].split(",")
                offset_x = float(offset_parts[0].strip())
                offset_y = float(offset_parts[1].strip())
                from_label = parts[1].strip()
                self.known_offsets[label] = (offset_x, offset_y, from_label)
                self.store_symbol(label)
                self.store_symbol(from_label)

                offset = Matrix(
                    [Rational(offset_parts[0].strip()), Rational(offset_parts[1].strip())]
                )
                equation = self.symbolic_vars[label] - self.symbolic_vars[from_label] - offset
                self.equations.extend(equation)

            elif "between" in line:
                parts = line.split(" is between ")
                label = parts[0].strip()
                locs = parts[1].split(" and ")
                loc1_label = locs[0].strip()
                loc2_label = locs[1].strip()
                self.known_betweens[label] = tuple(sorted((loc1_label, loc2_label)))
                self.store_symbol(label)
                self.store_symbol(loc1_label)
                self.store_symbol(loc2_label)

                equation = (
                    2 * self.symbolic_vars[label]
                    - self.symbolic_vars[loc1_label]
                    - self.symbolic_vars[loc2_label]
                )
                self.equations.extend(equation)
        return

    @staticmethod
    def compute_distance(loc1: Location, loc2: Location) -> float:
        return sqrt((loc1.x - loc2.x) ** 2 + (loc1.y - loc2.y) ** 2)

    @staticmethod
    def find_middle_between_locations(loc1: Location, loc2: Location, label: str) -> Location:
        mid_x = (loc1.x + loc2.x) / 2
        mid_y = (loc1.y + loc2.y) / 2
        return Location(label=label, x=mid_x, y=mid_y)

    @staticmethod
    def find_position(loc1: Location, offset_x: float, offset_y: float, label: str) -> Location:
        new_x = loc1.x + offset_x
        new_y = loc1.y + offset_y
        return Location(label=label, x=new_x, y=new_y)

    def find_location_by_label(self, label: str) -> Location | None:
        res = None

        if label in self.known_locations:
            res = self.known_locations[label]

        if label in self.known_offsets:
            offset_x, offset_y, from_label = self.known_offsets[label]

            if from_label in self.known_locations:
                from_loc = self.known_locations[from_label]
                res = self.find_position(from_loc, offset_x, offset_y, label)
            else:
                from_loc = self.find_location_by_label(from_label)
                if from_loc is not None:
                    res = self.find_position(from_loc, offset_x, offset_y, label)

        if label in self.known_betweens:
            loc1_label, loc2_label = self.known_betweens[label]
            if loc1_label in self.known_locations:
                loc1 = self.known_locations[loc1_label]
            else:
                loc1 = self.find_location_by_label(loc1_label)
            if loc2_label in self.known_locations:
                loc2 = self.known_locations[loc2_label]
            else:
                loc2 = self.find_location_by_label(loc2_label)

            if loc1 is not None and loc2 is not None:
                res = self.find_middle_between_locations(loc1, loc2, label)

        if res is not None:
            self.known_locations[label] = res
        return res


def solve_part_one(utils: LocationUtils, target_label: str = "SHOVEL") -> tuple[int, int]:
    target = utils.find_location_by_label(target_label)

    if target:
        return int(target.x), int(target.y)
    return (0, 0)


def solve_part_two(utils: LocationUtils, target_label: str = "X") -> tuple[int, int]:
    """
    Meh, I don't like linear programming, and all symbolic systems are not an easy for me
    But looks like here it is the best case. 
    I am lucky that input is small enough to bruteforce the solution
    """
    unknowns = []
    for point in utils.symbolic_vars.values():
        unknowns.extend(point)

    (solution,) = linsolve(utils.equations, *unknowns)

    x = y = 0
    x_symbol, y_symbol = utils.symbolic_vars[target_label]

    for point, solution_value in zip(unknowns, solution):
        # [print(attr) for attr in point.__dir__()]
        if point == x_symbol:
            x = solution_value
        if point == y_symbol:
            y = solution_value
    return (int(x), int(y))


if __name__ == "__main__":
    with open("day7.input", "r") as f:
        data = [x.strip() for x in f.read().strip().split("\n")]

    utils = LocationUtils()
    utils.process_raw_data(data)
    rest_part_one = solve_part_one(utils)
    print(rest_part_one)

    rest_part_two = solve_part_two(utils)
    print(rest_part_two)

    with open("day7.output", "w") as f:
        f.write(f"{rest_part_one}\n")
        f.write(f"{rest_part_two}\n")
