class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #GPT Helped
        buy=float('inf')
        sell=0
        for i in range(len(prices)):
            if prices[i]<buy:
                buy=prices[i]
            else:
                sell=max(sell,prices[i]-buy)
        return sell
        




        