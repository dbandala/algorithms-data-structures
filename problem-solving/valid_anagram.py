# Leetcode 242. Valid Anagram
# Given two strings s and t, return true if t is an anagram of s, and false otherwise.

# Example 1:
# Input: s = "anagram", t = "nagaram"
# Output: true

# Example 2:
# Input: s = "rat", t = "car"
# Output: false

# Constraints:
# 1 <= s.length, t.length <= 5 * 104
# s and t consist of lowercase English letters.
 

# Follow up: What if the inputs contain Unicode characters? How would you adapt your solution to such a case?



class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        Check if the input strings are anagrams of each other.
        
        Args:
        s (str): The first string.
        t (str): The second string.

        Returns:
        bool: True if t is an anagram of s, False otherwise.
        """

        # two strings are anagrams if they have identical character frequency counts

        if len(s) != len(t):
            return False

        count = {}
        for c in s:
            count[c] = count.get(c, 0) + 1

        for c in t:
            if c not in count:
                return False
            count[c] -= 1
            if count[c] < 0:
                return False

        return True



# Test cases
solution = Solution()
print(solution.isAnagram("anagram", "nagaram"))  # Output: true
print(solution.isAnagram("rat", "car"))          # Output: false
# hard example
print(solution.isAnagram("a" * 10000 + "b", "a" * 10000 + "c"))  # Output: false
