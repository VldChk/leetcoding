def part_one(data: list[str], n: int, m: int) -> int:
    result = 0
    for i in range(n):
        for j in range(m):
            if data[i][j] != '#':
                continue
            square_range = min(n-i, m-j)
            k = 1
            while k < square_range:
                if data[i+k][j] == data[i+k][j+k] == data[i][j+k] == '#':
                    result += 1
                k += 1
    return result


def part_two_with_rotation(data: list[str], n: int, m: int) -> int:
    result = 0
    for i in range(n):
        for j in range(m):
            square_range = min(n-i, m-j)
            k = 1
            while k < square_range:
                for x in range(k):
                    rotation_positions = [
                        (i, j + x),
                        (i + x, j + k),         # 90°
                        (i + k, j + k - x),  # 180°
                        (i + k - x, j),         # 270°
                    ]
                    if all(data[rx][ry] == '#' for rx, ry in rotation_positions):
                        result += 1
                k += 1
                
    return result


if __name__ == '__main__':
    with open('day3.input', 'r') as f:
        data = [x.strip() for x in f.read().strip().split('\n')]

    n = len(data)
    m = len(data[0]) if n > 0 else 0
    result_part_one = part_one(data, n, m)
    result_part_two = part_two_with_rotation(data, n, m)
    with open('day3.output', 'w') as f:
        f.write(str(result_part_one))
        f.write('\n')
        f.write(str(result_part_two))
        