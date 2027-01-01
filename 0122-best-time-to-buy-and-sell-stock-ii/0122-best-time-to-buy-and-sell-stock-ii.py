class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        i=0
        j=1
        max_profit=0
        while i<(len(prices)-1):
            if prices[i]<prices[j]:
                max_profit+=(prices[j]-prices[i])
                i+=1
                j+=1
            else:
                i+=1
                j+=1
        return max_profit
            
            
        