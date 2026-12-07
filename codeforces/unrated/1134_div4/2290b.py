def solve(n: int, s: str) -> int:
    res = 0
    curr_state = "R"
    opposite_state = {"R": "B", "B": "R"}

    for ch in s:
        if ch != curr_state:
            res += 1
        else:
            curr_state = opposite_state[curr_state]

    return res




if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        s = input().strip()
        print(solve(n, s))