from itertools import groupby

def solve(n: int, a: list[int]) -> list[int]:
    a.sort()
    groups = [(x, len(list(g))) for x, g in groupby(a)]

    l, r = 0, len(groups) - 1
    min_count = groups[l][1]
    max_count = groups[r][1]

    cost = 0
    operations = 0

    while l < r:
        min_gap = groups[l + 1][0] - groups[l][0]
        max_gap = groups[r][0] - groups[r - 1][0]

        if max_count < min_count or (
            max_count == min_count and max_gap <= min_gap
        ):
            # Lock maximums, increment everything else
            cost += max_count * max_gap
            operations += max_gap

            r -= 1
            max_count += groups[r][1]

        else:
            # Lock minimums, decrement everything else
            cost += min_count * min_gap
            operations += min_gap

            l += 1
            min_count += groups[l][1]
    
    return [cost, operations]



if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a = list(map(int, input().strip().split()))
        print(*solve(n ,a))