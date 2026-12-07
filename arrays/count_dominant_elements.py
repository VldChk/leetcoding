"""
LeetCode 4120 - Count Dominant Elements  (Easy, Weekly Contest 529)
https://leetcode.com/problems/count-dominant-elements/

An element is dominant if it is greater than or equal to the average of its
immediate neighbours. A lone element is dominant. Return how many dominant
elements nums has. 1 <= len(nums) <= 100, 1 <= nums[i] <= 100.

Examples:
  [1, 10, 2] -> 1
  [6, 4, 2]  -> 2
  [7]        -> 1

Solution idea:
  One pass. The two ends compare with their only neighbour, every other
  element with the average of both. O(n) time, O(1) space.
"""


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



if __name__ == "__main__":
    s = Solution()
    assert s.countDominantElements([1, 10, 2]) == 1
    assert s.countDominantElements([6, 4, 2]) == 2
    assert s.countDominantElements([7]) == 1
    print("count_dominant_elements.py: all tests passed")
