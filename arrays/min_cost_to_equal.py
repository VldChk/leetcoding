# 4121 from 529 contest

class Solution:
    def minCost(self, nums: list[int]) -> int | float:
        n = len(nums)
        res = float('inf')
        i = 1
        while i < n-1:
            current_cost = nums[i] * i if nums[i] != nums[i-1] else 0
            while i+1 < n-1 and nums[i] == nums[i+1]:
                i += 1

            current_cost += nums[i] * (n-i-1) if nums[i] != nums[i+1] else 0

            res = min(res, current_cost)
            i += 1

        return res

        