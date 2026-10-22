# Leetcode 20. Valid Parentheses
# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input
# string is valid.
# An input string is valid if: Open brackets must be closed by the same type of brackets. Open brackets must be
# closed in the correct order. Every close bracket has a corresponding open bracket of the same type.

# Example 1:
# Input: s = "()"
# Output: true

# Example 2:
# Input: s = "()[]{}"
# Output: true

# Example 3:
# Input: s = "(]"
# Output: false

# Constraints:
# 1 <= s.length <= 10^4
# s consists of parentheses only '()[]{}'.

class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        brackets = {'(': ')', '{': '}', '[': ']'}
        stack = []
        for char in s:
            # If the character is an opening bracket, push it onto the stack. If it is a closing bracket, check if it matches the top of the stack.
            if char in brackets:
                stack.append(char)  # Push the opening bracket onto the stack
            elif not stack or brackets[stack.pop()] != char:  # Check if the closing bracket matches the top of the stack
                return False
        return not stack
