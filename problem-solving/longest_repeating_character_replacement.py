# Leetcode 424. Longest Repeating Character Replacement
# You are given a string s and an integer k. You can choose any character of the string and change it to any other uppercase English character. You can perform this operation at most k times.

# Return the length of the longest substring containing the same letter you can get after performing the above operations.

# Example 1:
# Input: s = "ABAB", k = 2
# Output: 4
# Explanation: Replace the two 'A's with two 'B's or vice versa.

# Example 2:
# Input: s = "AABABBA", k = 1
# Output: 4
# Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".
# The substring "BBBB" has the longest repeating letters, which is 4.
# There may exists other ways to achieve this answer too.

# Constraints:
# 1 <= s.length <= 105
# s consists of only uppercase English letters.
# 0 <= k <= s.length

from collections import defaultdict


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        :type s: str
        :type k: int
        :rtype: int


        """

        longest = 0
        left = 0
        max_freq = 0

        frequency_map = defaultdict(int)

        for right in range(len(s)):
            c = s[right]
            frequency_map[c] += 1
            max_freq = max(max_freq, frequency_map[c])
            # shrink the window until the number of characters to replace is <= k - until the window is valid
            while (right - left + 1)-max_freq > k:
                left_c = s[left]
                frequency_map[left_c] -= 1
                max_freq = max(max_freq, frequency_map[left_c])
                left += 1
            longest = max(longest, right-left+1)

        return longest


# Test cases
solution = Solution()
print(solution.characterReplacement("ABAB", 2))  # Output: 4
# hard example
print(solution.characterReplacement("AABABBA", 1))  # Output: 4