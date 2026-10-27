# Leetcode 567. Permutation in String
# Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise.

# In other words, return true if one of s1's permutations is the substring of s2.

# Example 1:
# Input: s1 = "ab", s2 = "eidbaooo"
# Output: true
# Explanation: s2 contains one permutation of s1 ("ba").

# Example 2:
# Input: s1 = "ab", s2 = "eidboaoo"
# Output: false

# Constraints:
# 1 <= s1.length, s2.length <= 104
# s1 and s2 consist of lowercase English letters.


from collections import defaultdict

class OptimalSolution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """

        need = defaultdict(int)

        for c in s1:
            need[c] += 1

        required = len(need)

        left = 0
        matches = 0
        window_freq = defaultdict(int)
        for right in range(len(s2)):
            c = s2[right]
            window_freq[c] += 1
  
            if c in need and window_freq[c] == need[c]:
                matches += 1

            if matches == required:
                return True

            # shrink window from left while window invalid
            while left <= right and window_freq[c] > need[c]:
                c_left = s2[left]
                if c_left in need and window_freq[c_left] == need[c_left]:
                    matches -= 1
                window_freq[c_left] -= 1
                left += 1

        return False


from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        target = Counter(s1)
        
        for i in range(len(s2) - k + 1):
            window = Counter(s2[i:i + k])

            if window == target:
                return True

        return False


# Test cases
print(Solution().checkInclusion("ab", "eidbaooo"))  # True
print(OptimalSolution().checkInclusion("ab", "eidboaoo"))  # False
print(Solution().checkInclusion("ab", "eidbaooo"))  # True
print(Solution().checkInclusion("ab", "eidboaoo"))  # False





