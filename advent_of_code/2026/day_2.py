from collections import Counter

# maybe it is mine only, idk
PATTERN = "roygbv"


def solve_part1(data: str) -> int:
    res = 0
    for ch in data:
        while PATTERN[res % 6] != ch:
            res += 1
        res += 1
    return res - 1


def solve_part2(data: str) -> int:
    c = Counter(data)
    res = 0
    prev_ch = ""
    if "r" in c:
        res += c["r"] * 6
    for i, ch in enumerate(reversed(PATTERN)):
        if ch in c:
            if ch == "r":
                continue
            if i == 0:
                res += PATTERN.index(ch) + (0 if "r" in c else 1)
            else:
                res += len(PATTERN) - (PATTERN.index(prev_ch) - PATTERN.index(ch))
            res += (c[ch] - 1) * 6
            prev_ch = ch
    return res


if __name__ == "__main__":
    with open("day2.input", "r") as f:
        data = f.read().strip()

    res_part1 = solve_part1(data)
    res_part2 = solve_part2(data)

    with open("day2.output", "w") as f:
        f.write(str(res_part1) + "\n")
        f.write(str(res_part2))
