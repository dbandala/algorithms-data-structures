# Leetcode 121. Best Time to Buy and Sell Stock
# You are given an array prices where prices[i] is the price of a given stock on the ith day.

# You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.

# Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.

# Example 1:
# Input: prices = [7,1,5,3,6,4]
# Output: 5
# Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
# Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.

# Example 2:
# Input: prices = [7,6,4,3,1]
# Output: 0
# Explanation: In this case, no transactions are done and the max profit = 0.

# Constraints:
# 1 <= prices.length <= 105
# 0 <= prices[i] <= 104


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        """
        prices: list[int]
        rtype: int
        """
        max_profit = 0
        profit = 0
        min_price = prices[0]

        for i in range(1, len(prices)):
            profit = prices[i] - min_price
            max_profit = max(max_profit, profit)
            min_price = min(min_price, prices[i])

        return max_profit

    def maxProfitWithIndexes(self, prices: list[int]) -> tuple[int, int, int]:
        """
        prices: list[int]
        rtype: tuple[int, int, int]  # (max_profit, buy_index, sell_index)
        """
        max_profit = 0
        profit = 0
        min_price = prices[0]
        buy_index = 0
        sell_index = 0

        for i in range(1, len(prices)):
            profit = prices[i] - min_price
            if profit > max_profit:
                max_profit = profit
                sell_index = i
            if prices[i] < min_price:
                min_price = prices[i]
                buy_index = i

        return max_profit, buy_index, sell_index


# Test cases
solution = Solution()
print(solution.maxProfit([7,1,5,3,6,4]))  # Output: 5
print(solution.maxProfit([7,6,4,3,1]))    # Output: 0
print(solution.maxProfitWithIndexes([7,1,5,3,6,4]))  # Output: (5, 1, 4)
print(solution.maxProfitWithIndexes([7,6,4,3,1]))    # Output: (0, 0, 0)
