# Leetcode 209. Minimum Size Subarray Sum
# Given an array of positive integers nums and a positive integer target, return the minimal length of a subarray whose sum is greater than or equal to target. If there is no such subarray, return 0 instead.

# Example 1:
# Input: target = 7, nums = [2,3,1,2,4,3]
# Output: 2
# Explanation: The subarray [4,3] has the minimal length under the problem constraint.

# Example 2:
# Input: target = 4, nums = [1,4,4]
# Output: 1

# Example 3:
# Input: target = 11, nums = [1,1,1,1,1,1,1,1]
# Output: 0

# Constraints:
# 1 <= target <= 109
# 1 <= nums.length <= 105
# 1 <= nums[i] <= 104
 
# Follow up: If you have figured out the O(n) solution, try coding another solution of which the time complexity is O(n log(n)).

import bisect


class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        left = 0
        shortest = n + 1
        window_sum = 0

        for right in range(n):
            window_sum += nums[right]
            while window_sum >= target:
                shortest = min(shortest, right-left+1)
                window_sum -= nums[left]
                left += 1

        return shortest if shortest != n + 1 else 0

    def minSubArrayLen2(self, target: int, nums: list[int]) -> int:
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        prefix = [0] * (n + 1)
        for i, num in enumerate(nums):
            prefix[i + 1] = prefix[i] + num

        shortest = n + 1
        for right in range(1, n + 1):
            goal = prefix[right] - target
            # Find the rightmost left such that prefix[left] <= goal,
            # i.e. the largest window [left, right) with sum >= target.
            left = bisect.bisect_right(prefix, goal, 0, right) # Time complexity: O(log n)
            if left > 0:
                shortest = min(shortest, right - (left - 1))

        return shortest if shortest != n + 1 else 0
