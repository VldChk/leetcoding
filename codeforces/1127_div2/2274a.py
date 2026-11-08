def solve(n: int, a_list: list[int]) -> int:
    current_index = 0

    for i in range(n - 1, -1, -1):
        if a_list[i] > current_index:
            current_index = (a_list[i] + (a_list[i] - current_index))
        elif a_list[i] < current_index:
            current_index = (a_list[i] - (current_index - a_list[i]))
    
    return current_index // 2
        


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a_list = [int(x) for x in input().strip().split()]
        print(solve(n, a_list))