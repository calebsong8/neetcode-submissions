class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        '''
        Have one pointer continually move forward (for loop)
        Have the other pointer move to the lowest point before it
        if there's a lower point at the right pointer jump te left to the right
        [10, 1l, 5, 6, 7, 1r]
        l, r
        '''
        l = 0
        maxProfit = 0
        for r in range(1, len(prices)):
            if prices[l] > prices[r-1]:
                l = r-1
            profit = prices[r] - prices[l]
            maxProfit = max(maxProfit, profit)
        return maxProfit