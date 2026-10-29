# Leetcode 918. Maximum Sum Circular Subarray
# Given a circular integer array nums of length n, return the maximum possible sum of a non-empty subarray of nums.

# A circular array means the end of the array connects to the beginning of the array. Formally, the next element of nums[i] is nums[(i + 1) % n] and the previous element of nums[i] is nums[(i - 1 + n) % n].

# A subarray may only include each element of the fixed buffer nums at most once. Formally, for a subarray nums[i], nums[i + 1], ..., nums[j], there does not exist i <= k1, k2 <= j with k1 % n == k2 % n.

# Example 1:
# Input: nums = [1,-2,3,-2]
# Output: 3
# Explanation: Subarray [3] has maximum sum 3.

# Example 2:
# Input: nums = [5,-3,5]
# Output: 10
# Explanation: Subarray [5,5] has maximum sum 5 + 5 = 10.

# Example 3:
# Input: nums = [-3,-2,-3]
# Output: -2
# Explanation: Subarray [-2] has maximum sum -2.

# Constraints:
# n == nums.length
# 1 <= n <= 3 * 104
# -3 * 104 <= nums[i] <= 3 * 104


class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        """
        nums: list[int]
        rtype: int
        """
        total = sum(nums)

        # Case 1: standard Kadane's for max subarray sum
        curr_max = max_sum = nums[0]
        for num in nums[1:]:
            curr_max = max(num, curr_max+num)
            max_sum = max(max_sum, curr_max)

        # if all negative -> best answer is just the max single/non-wrapping subarray
        if max_sum < 0:
            return max_sum

        # Case 2: Kadane's for min subarray sum, then wrap_sum = total = min_sum
        curr_min = min_sum = nums[0]
        for num in nums[1:]:
            curr_min = min(num, curr_min+num)
            min_sum = min(min_sum, curr_min)

        wrap_sum = total - min_sum

        return max(max_sum, wrap_sum)


    def maxSubarraySumCircularWithDp(self, nums: list[int]) -> int:
        n = len(nums)
        dp_max = [nums[0]] + [0] * (n-1)
        dp_min = [nums[0]] + [0] * (n-1)
        tsum = nums[0]
        res_max = nums[0]
        res_min = nums[0]

        for i in range(1, n):
            tsum += nums[i]
            dp_max[i] = max(dp_max[i-1] + nums[i], nums[i])
            dp_min[i] = min(dp_min[i-1] + nums[i], nums[i])

            res_max = max(res_max, dp_max[i])
            res_min = min(res_min, dp_min[i])
        
        return max(res_max, tsum-res_min) if tsum!=res_min else res_max


# Test cases
sol = Solution()
print(sol.maxSubarraySumCircular([1,-2,3,-2]))  # Output: 3
print(sol.maxSubarraySumCircular([5,-3,5]))     # Output: 10
print(sol.maxSubarraySumCircular([-3,-2,-3]))   # Output: -2
print(sol.maxSubarraySumCircularWithDp([1,-2,3,-2]))  # Output: 3
print(sol.maxSubarraySumCircularWithDp([5,-3,5]))     # Output: 10
print(sol.maxSubarraySumCircularWithDp([-3,-2,-3]))   # Output: -2

