import math


def solve(n:int, a_list:list[int]) -> int:
    d = {}
    i = 0
    overlaps = 0
    while i < n-4:
        t = a_list[i] + a_list[i+2] - a_list[i+4]
        if t in d:
            d[t] += 1
        else:
            d[t] = 1
        
        if i >= 2:
            overlaps += (a_list[i-2] + a_list[i] - a_list[i+2] == t)
        
        if i >= 4:
            overlaps += (a_list[i-4] + a_list[i-2] - a_list[i] == t)
        
        i += 1
    
    res = 0 

    for values in d.values():
        if values >= 2:
            res += math.comb(values, 2)

    return res - overlaps



if __name__ == '__main__':
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        a_list = [int(x) for x in input().strip().split()]
        print(solve(n, a_list))