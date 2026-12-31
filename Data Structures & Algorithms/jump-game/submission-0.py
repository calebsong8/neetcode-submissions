class Solution:
    def canJump(self, nums: List[int]) -> bool:
        '''
        can we just use dynamic programming here?
        true if we can reach the last index from index i, false if not
        store for each index i in memo
        '''
        memo = {}
        def dfs(i):
            if i >= len(nums) - 1:
                return i == len(nums) - 1
            if i in memo:
                return memo[i]
            for j in range(1, nums[i]+1):
                if dfs(i+j):
                    memo[i] = True
                    return True
            memo[i] = False
            return False
        return dfs(0)
            
