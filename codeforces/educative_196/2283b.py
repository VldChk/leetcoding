def solve(a: list[int], n: int) -> int:
    div: dict[int, int] = {}

    a.sort()

    # brute force
    for i in a:
        is_in_d = False
        for d in div:
            if i % d == 0:
                div[d] += 1
                is_in_d = True
                # break
        if not is_in_d:
            div[i] = 1
    return n - max(div.values())



if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n= int(input().strip())
        a = [int(x) for x in input().strip().split()]
        print(solve(a, n))