"""
LeetCode 4121 - Minimum Cost to Make All Array Elements Equal  (Medium, Weekly Contest 529)
https://leetcode.com/problems/minimum-cost-to-make-all-array-elements-equal/

Pick an index i with 0 < i < n-1, then either set everything left of i to
nums[i] (cost i * nums[i]) or everything right of i to nums[i]
(cost (n-i-1) * nums[i]). Any number of such operations, in any order.
Return the minimum total cost to make all elements equal.
3 <= n <= 10^5, 1 <= nums[i] <= 10^9.

Examples:
  [1, 2, 3]             -> 4
  [3, 3, 3, 6, 3, 3]    -> 9
  [3, 4, 4, 5, 4, 4, 3] -> 20

Solution idea:
  Only inner indices can be a source, so the final value is the value of
  some run of equal elements that touches indices 1..n-2. For a run from i
  to j, pay nums[i] * i to fill the left side and nums[j] * (n-j-1) to fill
  the right side, skipping a side the run already reaches. Take the minimum
  over all runs. O(n) time, O(1) space.
"""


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




if __name__ == "__main__":
    s = Solution()
    assert s.minCost([1, 2, 3]) == 4
    assert s.minCost([3, 3, 3, 6, 3, 3]) == 9
    assert s.minCost([3, 4, 4, 5, 4, 4, 3]) == 20
    print("min_cost_to_equal.py: all tests passed")
