def solve(a: list[int], k: int, n: int) -> tuple[str, list[int] | None]:
    a.sort()
    offset = n-k
    pleasant = a[offset:]
    others = a[:offset]
    others.sort(reverse=True)

    mx = pleasant[-1]

    if others and mx == others[0]:
        return ("NO", None)
    pleasant.extend(others)
    return ("YES", pleasant)


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, k = (int(x) for x in input().strip().split(' '))
        a = [int(x) for x in input().strip().split(' ')]
        answer, array = solve(a, k, n)
        print(answer)
        if array:
            print(' '.join(map(str, array)))