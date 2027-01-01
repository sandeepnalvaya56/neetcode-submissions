class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [10,1,5,6,7,1] , [1,10,5,6,7,1]
        # first move 
        n=len(prices)
        i=0
        j=1
        max_profit = 0
        while i < j and j < n:
            max_profit = max(max_profit, prices[j] - prices[i])
            if prices[j] < prices[i]:
                i=j
                j+=1
            else:
                j+=1
        return max_profit
            
            