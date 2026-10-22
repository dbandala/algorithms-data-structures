# Leetcode 75. Sort Colors
# You are given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

# We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

# You must solve this problem without using the library's sort function.

# Example 1:
# Input: nums = [2,0,2,1,1,0]
# Output: [0,0,1,1,2,2]
# Explanation:
# The array has two 0s, two 1s, and two 2s. Sorting them in-place places all 0s first, then all 1s, then all 2s.

# Example 2:
# Input: nums = [2,0,1]
# Output: [0,1,2]
# Explanation:
# The array has one each of 0, 1, and 2, arranged in-place in the order 0, 1, 2.

# Constraints:
# n == nums.length
# 1 <= n <= 300
# nums[i] is either 0, 1, or 2.
 

# Follow up: Could you come up with a one-pass algorithm using only constant extra space?


class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.

        Since there are only 3 distinct values (0, 1, 2), you can sort in a single pass with O(1) extra space using three pointers that partition the array into four regions as you scan:

        [0, low) → all 0s (settled)
        [low, mid) → all 1s (settled)
        [mid, high] → unknown, still to be processed
        (high, n-1] → all 2s (settled)

        """
        low, mid, high = 0, 0, len(nums)-1

        while mid <= high:
            if nums[mid] == 0:
                swap_num = nums[low]
                nums[low] = nums[mid]
                nums[mid] = swap_num
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            elif nums[mid] == 2:
                swap_num = nums[mid]
                nums[mid] = nums[high]
                nums[high] = swap_num
                high -= 1


# Test cases
solution = Solution()
nums1 = [2,0,2,1,1,0]
solution.sortColors(nums1)
print(nums1)  # Output: [0,0,1,1,2,2]

nums2 = [2,0,1]
solution.sortColors(nums2)
print(nums2)  # Output: [0,1,2]
