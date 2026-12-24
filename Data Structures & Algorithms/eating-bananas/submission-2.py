class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        '''
        how to check a value satisfies the task?
        for each val check how long itd take to get the pile
        '''
        def pileTime(val):
            hours = 0
            for pile in piles:
                hours += math.ceil(pile / val)
            return hours
        
        l, r = 1, max(piles)

        while l < r:
            mid = (l + r) // 2
            if pileTime(mid) > h:
                l = mid + 1
            else:
                r = mid
        
        return l