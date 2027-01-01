class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit=0
        curr_profit=0
        buy=prices[0]
        for i in range(1,len(prices)):
            if prices[i]>buy:
                curr_diff=prices[i]-buy
                if curr_diff>curr_profit:
                    curr_profit=curr_diff
                else:
                    buy=prices[i]
                    profit+=curr_profit
                    curr_profit=0
            else:
                buy=prices[i]
                profit+=curr_profit
                curr_profit=0
        profit+=curr_profit
        return profit          
            
        