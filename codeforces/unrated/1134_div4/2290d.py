def solve(n: int, s: str) -> int:
    intervals = []

    for i in range (n//2):
        if s[i] != s[n-i-1]:
            curr_interval = sorted([s[i], s[n-i-1]])
            n_intervals = []
            for j in range(len(intervals)):
                # merge if overlapping
                int = intervals[j]
                if curr_interval[0] <= int[1] and curr_interval[1] >= int[0]:
                    curr_interval = [min(curr_interval[0], int[0]), max(curr_interval[1], int[1])]
                    if curr_interval[0] == 'a' and curr_interval[1] == 'z':
                        return 25
                    continue
                n_intervals.append(int)
            else:
                n_intervals.append(curr_interval)
            intervals = sorted(n_intervals)
    res = 0
    for interval in intervals:
        res += ord(interval[1]) - ord(interval[0])
    return res


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        s = input().strip()
        print(solve(n, s))