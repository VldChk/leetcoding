def solve(n: int, x: int, a_list: list[int]) -> int:
    def _count_extra_dots(a_list: list[int], k: int) -> int:
        isolated = []
        for i in range(n):
            left = i > 0 and a_list[i] - a_list[i - 1] <= k
            right = i < n - 1 and a_list[i + 1] - a_list[i] <= k
            if not left and not right:
                isolated.append(a_list[i])
        
        count = 0
        j = 0

        while j < len(isolated):
            count += 1
            if (j + 1 < len(isolated) and isolated[j + 1] - isolated[j] <= 2*k):
                j += 2
            else:
                j += 1
        return count

    min_idx = 1
    max_idx = a_list[-1] - a_list[0]

    while min_idx < max_idx:
        mid = (min_idx + max_idx) // 2
        if _count_extra_dots(a_list, mid) <= x:
            max_idx = mid
        else:
            min_idx = mid + 1
    return min_idx


if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n, x = (int(x) for x in input().strip().split())
        a_list = [int(x) for x in input().strip().split()]
        print(solve(n, x, a_list))