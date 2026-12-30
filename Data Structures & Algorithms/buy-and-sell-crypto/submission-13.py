class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        currMin = prices[0]
        res = 0

        for price in prices[1:]:
            res = max(res, price - currMin)
            currMin = min(currMin, price)
        
        return res