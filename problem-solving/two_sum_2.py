# Leetcode 167. Two Sum II - Input Array Is Sorted
# You are given a 1-indexed array of integers numbers that is already sorted in non-decreasing order.

# Find two numbers such that they add up to a specific target number. Let these two numbers be numbers[index1] and numbers[index2] where 1 <= index1 < index2 <= numbers.length.

# Return the indices of the two numbers index1 and index2 as an integer array [index1, index2] of length 2.

# The tests are generated such that there is exactly one solution. You may not use the same element twice.

# Your solution must use only constant extra space.

# Example 1:
# Input: numbers = [2,7,11,15], target = 9
# Output: [1,2]
# Explanation: The sum of 2 and 7 is 9. Therefore, index1 = 1, index2 = 2. We return [1, 2].

# Example 2:
# Input: numbers = [2,3,4], target = 6
# Output: [1,3]
# Explanation: The sum of 2 and 4 is 6. Therefore index1 = 1, index2 = 3. We return [1, 3].

# Example 3:
# Input: numbers = [-1,0], target = -1
# Output: [1,2]
# Explanation: The sum of -1 and 0 is -1. Therefore index1 = 1, index2 = 2. We return [1, 2].
 
# Constraints:
# 2 <= numbers.length <= 3 * 104
# -1000 <= numbers[i] <= 1000
# numbers is sorted in non-decreasing order.
# -1000 <= target <= 1000
# The tests are generated such that there is exactly one solution.

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        """
        Find two numbers in the sorted array that add up to the target.

        Args:
        numbers (list[int]): The sorted array of integers.
        target (int): The target sum.

        Returns:
        list[int]: The 1-indexed positions of the two numbers that add up to the target.
        """
        left, right = 0, len(numbers) - 1

        while left < right:
            current_sum = numbers[left] + numbers[right]
            if current_sum == target:
                return [left+1, right+1]
            if current_sum < target:
                left += 1
            else:
                right -= 1

        return []

# Test cases
solution = Solution()
print(solution.twoSum([2,7,11,15], 9))  # Output: [1,2]
print(solution.twoSum([2,3,4], 6))      # Output: [1,3]
print(solution.twoSum([-1,0], -1))      # Output: [1,2]
