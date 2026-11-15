class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        buy = prices[0]
        
        for price in prices:
            if price < buy:
                buy = price
            else:
                sell = price
                profit = max(profit, (sell - buy))
        return profit