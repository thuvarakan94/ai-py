"""LeetCode 20. Valid Parentheses.

Problem: Decide whether every opening bracket is matched by the correct
closing bracket and whether the pairs are properly nested.

Approach: Push the expected closing bracket for each opening bracket. A
closing bracket must match the top of the stack. The stack must end empty.

Complexity: O(n) time and O(n) extra space.
"""

class Solution:
    def isValid(self, s: str) -> bool:
        closing_for = {"(": ")", "[": "]", "{": "}"}
        expected: list[str] = []
        for character in s:
            if character in closing_for:
                expected.append(closing_for[character])
            elif not expected or expected.pop() != character:
                return False
        return not expected
