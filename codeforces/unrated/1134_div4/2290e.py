def solve(n: int, k: int, a: list) -> str:
    is_alice_move = True

    for i in range(0, n, k + 1):
        if a[i] % 2:
            is_alice_move = not is_alice_move

    return "Bob" if is_alice_move else "Alice"
        


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, k = map(int, input().strip().split())
        a = list(map(int, input().strip().split()))
        print(solve(n, k, a))