class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        '''
        Every time, you could add an amount of each of the coins in coin
        We can define a dfs where we choose whether to add any amount of the
        coins in, and store the minimum amount of coins needed in a cache
        Return 1 if the target amout is reached, and add 1 to the return of dfs
        for each coin processed
        To account for the amount going over, we can check to see ifthe sum of the coin and the current amount goes over for each of the coins and skip dfs if so
        If the total amount goes over, then retur
        '''
        cache = {}
        def dfs(curr):
            if curr in cache:
                return cache[curr]
            if curr == amount:
                return 0
            res = float('inf')
            for coin in coins:
                if curr + coin <= amount:
                    res = min(res, 1 + dfs(curr+coin))
            cache[curr] = res
            return res
        res = dfs(0)
        return res if res != float('inf') else -1