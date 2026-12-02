"""LeetCode 242. Valid Anagram.

Problem: Decide whether two strings contain the same characters with the
same multiplicities, regardless of their order.

Approach: Count the characters in each string with Counter and compare
the two frequency mappings.

Complexity: O(n + m) time for string lengths n and m and O(k) extra space
for k distinct characters across both strings. With lowercase English letters,
k is at most 26, so the extra space is O(1) for the original problem.
"""

from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)
