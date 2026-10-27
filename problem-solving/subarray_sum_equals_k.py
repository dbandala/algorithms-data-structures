# Leetcode 560. Subarray Sum Equals K
# Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.

# A subarray is a contiguous non-empty sequence of elements within an array.

# Example 1:
# Input: nums = [1,1,1], k = 2
# Output: 2

# Example 2:
# Input: nums = [1,2,3], k = 3
# Output: 2

# Constraints:
# 1 <= nums.length <= 2 * 104
# -1000 <= nums[i] <= 1000
# -107 <= k <= 107


from collections import defaultdict

class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        """
        nums: List[int]
        k: int
        rtype: int
        """
        result = 0

        curr_sum = 0
        counts = defaultdict(int)
        counts[0] = 1
        for num in nums:
            curr_sum += num
            if (curr_sum-k) in counts:
                result += counts[curr_sum-k]

            counts[curr_sum] += 1

        return result

