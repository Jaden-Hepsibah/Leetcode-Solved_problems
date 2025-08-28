# problem : Best Time to Buy and Sell Stock
#link : https://leetcode.com/problems/best-time-to-buy-and-sell-stock

class Solution(object):
    def maxProfit(self, prices):
        max_profit =0
        for i in range (len(prices)):
            for j in range (i+1, len(prices)):
                profit = prices[j]- prices[i]
                max_profit = max(max_profit, profit)
        return max_profit 
