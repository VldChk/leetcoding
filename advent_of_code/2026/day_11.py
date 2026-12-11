SLOT = "acc"
START_POS = 2026

def parse(line: str) -> tuple:
    tokens = line.split()
    op = tokens[0]
    if tokens[2] == op:
        x = int(tokens[4])
    else:
        x = int(tokens[2])

    cmd = tokens[3]

    if "if" in tokens:
        cmp = tokens[7]
        y = int(tokens[8])
    else:
        cmp = None
        y = None

    return (op, x, cmd, cmp, y)


def step(acc: int, ins: tuple) -> int:
    op, x, cmd, cmp, y = ins

    candidate_acc = acc

    if cmd == "+":
        candidate_acc += x
    elif cmd == "-":
        candidate_acc = (x-acc)

    if cmp is not None:
        if cmp == "<":
            if acc >= y:
                return acc
        elif cmp == ">":
            if acc <= y:
                return acc

    return candidate_acc


def run(program: list[tuple], acc: int) -> int:
    for ins in program:
        acc = step(acc, ins)
    return acc


def merge_intervals(intervals: list[tuple[tuple[int, int], int]]) -> list[tuple[tuple[int, int], int]]:
    events = {}

    for (low, high), count in intervals:
        events[low] = events.get(low, 0) + count
        events[high + 1] = events.get(high + 1, 0) - count

    result = []
    count = 0
    prev = None

    for pos in sorted(events):
        if events[pos] == 0:
            continue

        if prev is not None and count > 0:
            result.append(((prev, pos - 1), count))

        count += events[pos]
        prev = pos

    return result


def reverse_run(program: list[tuple], acc: int) -> int:
    bound = abs(acc) + sum(abs(ins[1]) for ins in program)
    intervals = [((-bound, bound), 1)]
    for ins in program:
        op, x, cmd, cmp, y = ins
        if cmp is None:
            for i in range(len(intervals)):
                low, high = intervals[i][0]
                if cmd == "+":
                    low += x
                    high += x
                elif cmd == "-":
                    low = x - low
                    high = x - high
                    if low > high:
                        low, high = high, low
                    
                intervals[i] = ((low, high), intervals[i][1])
        else:
            new_intervals = []

            for (low, high), count in intervals:
                if cmp == "<":
                    taken = (low, min(high, y - 1))
                    skipped = (max(low, y), high)

                elif cmp == ">":
                    taken = (max(low, y + 1), high)
                    skipped = (low, min(high, y))

                # Branch where the condition is satisfied
                a, b = taken

                if a <= b:
                    if cmd == "+":
                        a, b = a + x, b + x
                    elif cmd == "-":
                        a, b = x - b, x - a

                    new_intervals.append(((a, b), count))

                # Branch where the condition is not satisfied
                a, b = skipped

                if a <= b:
                    new_intervals.append(((a, b), count))

            intervals = merge_intervals(new_intervals)

    return sum(
        count
        for (low, high), count in intervals
        if low <= acc <= high
    )



def solve_part_one(data: list[str]) -> int:
    return run([parse(l) for l in data], START_POS)


def solve_part_two(data: list[str]) -> int:
    return reverse_run([parse(l) for l in data], START_POS)


if __name__ == "__main__":
    with open("day11.input", "r") as f:
        data = f.read().strip().split("\n")

    print(solve_part_one(data))
    print(solve_part_two(data))

    with open("day11.output", "w") as f:
        f.write(f"{solve_part_one(data)}\n")
        f.write(f"{solve_part_two(data)}\n")
    