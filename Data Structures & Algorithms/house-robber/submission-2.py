class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        Two choices: skip the house you're on or rob the house you're on and go
        to the next next house

        Return the max of those two choices

        Store the max amt you can get starting at a given house i in a cache
        '''
        cache = [-1] * len(nums)
        def dfs(i):
            if i >= len(nums):
                return 0
            if cache[i] != -1:
                return cache[i]
            cache[i] = max(nums[i]+dfs(i+2), dfs(i+1))
            return cache[i]
        return dfs(0)
