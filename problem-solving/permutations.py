# Leetcode 46. Permutations
# Given an array nums of distinct integers, return all the possible permutations. You can return the answer in any order.

# Example 1:
# Input: nums = [1,2,3]
# Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

# Example 2:
# Input: nums = [0,1]
# Output: [[0,1],[1,0]]

# Example 3:
# Input: nums = [1]
# Output: [[1]]

# Constraints:
# 1 <= nums.length <= 6
# -10 <= nums[i] <= 10
# All the integers of nums are unique.

class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]

        Time complexity: O(n * n!), where n is the length of nums. There are n! permutations and generating each permutation takes O(n) time.
        Space complexity: O(n * n!), as we store all the permutations in the result list.
        """
        result = []

        def backtrack(start):
            if start == len(nums):
                result.append(nums[:]) # snapshot
                return
            for i in range(start, len(nums)):
                nums[start], nums[i] = nums[i], nums[start]
                backtrack(start + 1)
                nums[start], nums[i] = nums[i], nums[start]  # backtrack
        backtrack(0)
        return result

    def permuteWithSet(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]

        Time complexity: O(n * n!), where n is the length of nums. There are n! permutations and generating each permutation takes O(n) time.
        Space complexity: O(n * n!), as we store all the permutations in the result list.
        """
        result = []
        path = []
        used = [False]*len(nums)

        def backtrack():
            if len(path) == len(nums):
                result.append(path[:]) # snapshot
                return
            for i, n in enumerate(nums):
                if used[i]:
                    continue
                used[i] = True
                path.append(n)
                backtrack()
                path.pop()
                used[i] = False

        backtrack()

        return result

# Test cases
solution = Solution()
print(solution.permute([1,2,3])) # [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
print(solution.permuteWithSet([1,2,3])) # [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

