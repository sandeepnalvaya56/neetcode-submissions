class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [10,1,5,6,7,1] , [1,10,5,6,7,1]
        # one pointer in present, one ALWAYS in future
        # anchor present to minimum found till now so you keep fishing for more profit and keep track of max profit so far
        # if a new minimum is found - which is only possible when all past dates prices are higher between past minimum and current minimum - then move to the new minimum

        i=0
        j=1
        max_profit=0
        while j<len(prices):
            if prices[j] > prices[i]:
                profit = prices[j] - prices[i]
                max_profit = max(max_profit, profit)
            else:
                i=j
            j+=1
        return max_profit
