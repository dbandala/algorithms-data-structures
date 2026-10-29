# Leetcode 974. Subarray Sums Divisible by K
# Given an integer array nums and an integer k, return the number of non-empty subarrays that have a sum divisible by k.

# A subarray is a contiguous part of an array.

# Example 1:
# Input: nums = [4,5,0,-2,-3,1], k = 5
# Output: 7
# Explanation: There are 7 subarrays with a sum divisible by k = 5:
# [4, 5, 0, -2, -3, 1], [5], [5, 0], [5, 0, -2, -3], [0], [0, -2, -3], [-2, -3]

# Example 2:
# Input: nums = [5], k = 9
# Output: 0

# Constraints:
# 1 <= nums.length <= 3 * 104
# -104 <= nums[i] <= 104
# 2 <= k <= 104

from collections import defaultdict

class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        """
        nums: list[int]
        k: int
        rtype: int

        Optimal approach: Use a prefix sum and a hashmap to count the remainders of the prefix sums modulo k. This allows us to efficiently find subarrays whose sum is divisible by k.
        We are looking for:
        prefix[i] = sum(nums[0]+...+nums[i-1])
        (prefix[i] - prefix[j]) % k == 0
        prefix[i]%k = prefix[j]%k
        Algorithm:
        1. Initialize a hashmap to store the count of remainders, with the initial remainder 0 having a count of 1.
        2. Iterate through the array, maintaining a running prefix sum.
        3. For each prefix sum, calculate the remainder when divided by k.
        4. If the remainder is negative, adjust it to be positive by adding k.
        5. Add the count of this remainder from the hashmap to the result.
        6. Increment the count of this remainder in the hashmap.

        Time complexity: O(n), where n is the length of the array nums.
        Space complexity: O(k), for storing the remainders in the hashmap.
        """

        count = defaultdict(int)
        count[0] = 1
        prefix_sum = 0
        result = 0

        for num in nums:
            prefix_sum += num
            rem = prefix_sum % k
            if rem < 0:
                rem += k
            result += count[rem]
            count[rem] += 1

        return result


# Test cases
solution = Solution()
print(solution.subarraysDivByK([4,5,0,-2,-3,1], 5))  # Output: 7
print(solution.subarraysDivByK([5], 9))  # Output: 0
