class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        max_profit = 0
        for i in range(len(prices)):
            if l < r and r < len(prices):
                curr_profit = prices[r] - prices[l]
                max_profit = max(max_profit, curr_profit)
                if prices[l] > prices[r]:
                    l = r
                    r += 1
                else: 
                    r += 1
        return max_profit
            