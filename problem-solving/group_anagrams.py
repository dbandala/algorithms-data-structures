# Leetcode 49 Group Anagrams
# Given an array of strings strs, group the anagrams together. You can return the answer in any order.
# An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.

from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """
        Group the input list of strings into anagrams.
        
        Args:
        strs (list[str]): The list of strings to group.

        Returns:
        list[list[str]]: A list of lists, where each sublist contains anagrams.

        Instead of sorting (which costs k log k per string), build a frequency signature: count occurrences of each of the 26 lowercase letters, and use that fixed-size count tuple/array as the dict key.

        Time complexity: O(n * k), where n is the number of strings and k is the maximum length of a string.
        Space complexity: O(n * k), where n is the number of strings and k is the maximum length of a string.
        """
        frequency_signature = defaultdict(list)
        for s in strs:
            count = [0]*26 # 26 lowercase letters in english abcedary
            for c in s:
                count[ord(c) - ord('a')] += 1
            frequency_signature[tuple(count)].append(s)

        return list(frequency_signature.values())



from collections import defaultdict, Counter

class CounterSolution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams = defaultdict(list)
        for s in strs:
            key = frozenset(Counter(s).items())
            anagrams[key].append(s)
        return list(anagrams.values())



class NaiveSolution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """
        Group the input list of strings into anagrams.
        
        Args:
        strs (list[str]): The list of strings to group.

        Returns:
        list[list[str]]: A list of lists, where each sublist contains anagrams.

        Time complexity: O(n * k * log(k)), where n is the number of strings and k is the maximum length of a string.
        Space complexity: O(n * k), where n is the number of strings and k is the maximum length of a string.
        """
        canonical_map = {}
        for s in strs:
            canonical = ''.join(sorted(s))
            if canonical not in canonical_map:
                canonical_map[canonical] = []
            canonical_map[canonical].append(s)

        return list(canonical_map.values())


# Test cases
sol = Solution()
print(sol.groupAnagrams(["eat","tea","tan","ate","nat","bat"])) # [["eat","tea","ate"],["tan","nat"],["bat"]]
print(sol.groupAnagrams([""])) # [[""]]
print(sol.groupAnagrams(["a"])) # [["a"]]