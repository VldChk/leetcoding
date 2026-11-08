def solve(abc_list: list[tuple[int, int, int]], k: int) -> int:
    INF = float("inf")

    def steps_to_positive(a: int, b: int, c: int) -> int | float:
        if a == b == c:
            return INF

        if a > b or b > c:
            return 0

        return min(b - a, c - b) + 1

    arr = [
        (a + b + c, (a, b, c), steps_to_positive(a, b, c))
        for a, b, c in abc_list
    ]

    arr.sort(key=lambda x: x[0])

    n = len(arr)

    level = arr[0][0]

    i = 0
    count = 0

    activation_cost = 0

    while True:
        while i < n and arr[i][0] == level:
            d = arr[i][2]
            count += 1

            if d == INF:
                return level

            activation_cost += 2 * d
            i += 1

        if i == n:
            if k < activation_cost:
                return level
    
            k -= activation_cost
            return level + k // count

        next_level = arr[i][0]
        diff = next_level - level

        needed = activation_cost + count * diff

        if k < needed:
            if k < activation_cost:
                return level

            k -= activation_cost
            return level + k // count

        k -= needed
        level = next_level

        activation_cost = 0


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, k = map(int, input().strip().split())
        abc_list = []
        for _ in range(n):
            abc_list.append(tuple(int(x) for x in input().strip().split()))
        print(solve(abc_list, k))