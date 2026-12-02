"""LeetCode 1. Two Sum.

Problem: Find the indices of two distinct entries whose sum is the target.
Exactly one pair exists, and either index order is valid.

Approach: Scan once and store each visited value with its index. Look up
the complement before storing the current index so it cannot match itself.

Complexity: O(n) expected time and O(n) extra space.
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}
        for index, number in enumerate(nums):
            complement = target - number
            if complement in seen:
                return [seen[complement], index]
            seen[number] = index
        raise ValueError("No two numbers add up to the target")
