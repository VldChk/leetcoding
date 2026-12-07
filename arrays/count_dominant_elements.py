class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 1
        res = 0
        for i, n in enumerate(nums):
            if i == 0:
                if n >= nums[i+1]:
                    res += 1
            elif i == len(nums) - 1:
                if n >= nums[i-1]:
                    res += 1
            else:
                if n >= (nums[i-1] + nums[i+1]) / 2:
                    res += 1

        return res
        