def is_pattern_length_pass(line: str, pattern: int) -> bool:
    for i in range(pattern):
        slice = {line[i + j * pattern] for j in range((len(line) - i + pattern - 1) // pattern)}
        if len(slice - {"?"}) > 1:
            return False
    return True


def solve(line: str) -> int:
    min_pattern_length = 1
    while not is_pattern_length_pass(line, min_pattern_length):
        min_pattern_length += 1
    return min_pattern_length


if __name__ == "__main__":
    with open("day4.input", "r") as f:
        data = [x.strip() for x in f.read().strip().split("\n")]

    result_part_one = sum(solve(s) for s in data)
    str_part_two = "".join(data)
    result_part_two = solve(str_part_two)
    with open("day4.output", "w") as f:
        f.write(str(result_part_one) + "\n" + str(result_part_two))
