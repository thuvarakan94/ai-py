"""LeetCode 704. Binary Search.

Problem: Return the target's index in a sorted list of distinct integers,
or -1 if the target is absent.

Approach: Compare the target with the midpoint of the remaining interval.
If they differ, discard the midpoint and the half that cannot contain it.

Complexity: O(log n) time and O(1) extra space.
"""

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            middle = (left + right) // 2
            if nums[middle] == target:
                return middle
            if nums[middle] < target:
                left = middle + 1
            else:
                right = middle - 1
        return -1
