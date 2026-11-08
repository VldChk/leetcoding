def solve(n: int, a_list: list[int]) -> int:
    min_s = max_s = answer = a_list[0]

    for i in range(1, n):
        a = a_list[i]
        answer = max(answer, a - min_s, a + max_s)

        min_s, max_s = (
            a + 2 * min(0, min_s),
            a + 2 * max(0, max_s),
        )

    return answer



if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a_list = [int(x) for x in input().strip().split()]
        print(solve(n, a_list))