"""LeetCode 121. Best Time to Buy and Sell Stock.

Problem: Given at least one daily price, find the largest profit from one
purchase and a sale on a later day. Return zero if no trade is profitable.

Approach: Track the lowest price seen so far. Evaluate each day's profit
against that minimum before updating it, then keep the best profit.

Complexity: O(n) time and O(1) extra space.
"""

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        lowest_price = prices[0]
        best_profit = 0
        for price in prices:
            best_profit = max(best_profit, price - lowest_price)
            lowest_price = min(lowest_price, price)
        return best_profit
