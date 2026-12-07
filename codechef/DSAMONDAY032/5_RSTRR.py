# cook your dish here
from collections import Counter
def solve(s: str) -> str:
    n = len(s)
    counts = Counter(s).most_common()
    if counts[0][1] > (n + 1) // 2:
        return "-1"

    result = [""] * n
    index = 0
    for char, count in counts:
        for _ in range(count):
            result[index] = char
            index += 2
            if index >= n:
                index = 1

    return "".join(result)


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        s = input().strip()
        print(solve(s))