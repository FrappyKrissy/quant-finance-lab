class Solution:

    def maxProfit(self, prices: list[int]) -> int:
        #each is a price of a given stock on ith day 
        #maximise profit by buying in lowest and selling in highest
        buy = prices[0]
        max_profit = 0
        for price in prices:
            if price < buy:
                buy = price 
            profit = price - buy
            if profit > max_profit:
                max_profit = profit
        return max_profit
