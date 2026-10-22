# Leetcode 217. Contains Duplicate
# Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.

# Example 1:
# Input: nums = [1,2,3,1]
# Output: true
# Explanation:
# The element 1 occurs at the indices 0 and 3.

# Example 2:
# Input: nums = [1,2,3,4]
# Output: false
# Explanation:
# All elements are distinct.

# Example 3:
# Input: nums = [1,1,1,3,3,4,3,2,4,2]
# Output: true

# Constraints:
# 1 <= nums.length <= 105
# -109 <= nums[i] <= 109


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        """
        Check if the input list contains any duplicate elements.
        
        Args:
        nums (list[int]): The list of integers to check for duplicates.

        Returns:
        bool: True if any value appears at least twice in the array, False otherwise.
        """

        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False


from collections import Counter

class Solution2:
    def containsDuplicate(self, nums: list[int]) -> bool:
       count = Counter(nums)
       return count.most_common(1)[0][1] > 1 


# Test cases
# Using Solution class
solution = Solution()
print(solution.containsDuplicate([1,2,3,1]))  # Output: True
print(solution.containsDuplicate([1,2,3,4]))  # Output: False
print(solution.containsDuplicate([1,1,1,3,3,4,3,2,4,2]))  # Output: True

# Using Solution2 class
solution2 = Solution2()
print(solution2.containsDuplicate([1,2,3,1]))  # Output: True
print(solution2.containsDuplicate([1,2,3,4]))  # Output: False
print(solution2.containsDuplicate([1,1,1,3,3,4,3,2,4,2]))  # Output: True
        