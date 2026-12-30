class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curr_high = prices[-1]
        max_profit = 0

        for i in range(len(prices) - 2, -1, -1):
            if prices[i] > curr_high:
                curr_high = prices[i]
            else:
                if (curr_high - prices[i]) > max_profit:
                    max_profit = curr_high - prices[i]
        return max_profit