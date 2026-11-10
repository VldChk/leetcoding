def solve(n: int, k: int, a: list[int], w: list[int]) -> int:
    a.sort(reverse=True)
    w.sort(reverse=True)
    res = 0
   
    mx = [None] * len(w)

    last_empty_seat = len(w) - 1
    
    for i in a:
        if w[-1] == 1:
            if mx[-1] is None:
                res += i * 2
                last_empty_seat -= 1
            else:
                res += i + mx[-1]
            w.pop()
            mx.pop()
            continue

        if last_empty_seat >= 0:
            mx[last_empty_seat] = i
            w[last_empty_seat] -= 1
            last_empty_seat -= 1
            continue

        w[-1] -= 1
    
    return res


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, k = map(int, input().strip().split())
        a = list(map(int, input().strip().split()))
        w = list(map(int, input().strip().split()))
        print(solve(n, k, a, w))