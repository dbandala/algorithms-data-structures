# Leetcode 128. Longest Consecutive Sequence
# Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.

# You must write an algorithm that runs in O(n) time.

# Example 1:
# Input: nums = [100,4,200,1,3,2]
# Output: 4
# Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.

# Example 2:
# Input: nums = [0,3,7,2,5,8,4,6,0,1]
# Output: 9

# Example 3:
# Input: nums = [1,0,1,2]
# Output: 3
 
# Constraints:
# 0 <= nums.length <= 105
# -109 <= nums[i] <= 109


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        """
        Find the length of the longest consecutive elements sequence in the input list.

        Args:
        nums (list[int]): The list of integers to analyze.

        Returns:
        int: The length of the longest consecutive elements sequence.

        Time complexity: O(n), where n is the number of elements in the input list.
        Space complexity: O(n), where n is the number of elements in the input list.
        """

        if not nums:
            return 0

        nums_set = set()
        for num in nums:
            nums_set.add(num)

        longest = 0
        for num in nums_set:
            # verify that num is not a sequence start
            if (num-1) in nums_set:
                continue
            current = num
            length = 1
            while current+1 in nums_set:
                current += 1
                length += 1
            longest = max(longest, length)

        return longest


# Test cases
solution = Solution()
print(solution.longestConsecutive([100,4,200,1,3,2]))  # Output: 4
print(solution.longestConsecutive([0,3,7,2,5,8,4,6,0,1]))  # Output: 9
print(solution.longestConsecutive([1,0,1,2]))  # Output: 3