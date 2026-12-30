class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        Rob but now nums[0] and nums[-1] are adjacent
        Two cases:
            Either you rob the first house and can't rob the end, OR you skip
            the first house and you CAN rob the end
        '''
        if len(nums) == 1:
            return nums[0]
            
        cache1 = [-1] * len(nums)
        cache2 = [-1] * len(nums)
        def dfs(i, robFirst):
            if robFirst:
                if i >= len(nums) - 1:
                    return 0
                if cache1[i] != -1:
                    return cache1[i]
                cache1[i] = max(nums[i]+dfs(i+2, robFirst), dfs(i+1, robFirst))
                return cache1[i]
            else:
                if i >= len(nums):
                    return 0
                if cache2[i] != -1:
                    return cache2[i]
                cache2[i] = max(nums[i]+dfs(i+2, robFirst), dfs(i+1, robFirst))
                return cache2[i]
        
        res = max(nums[0]+dfs(2, True), dfs(1, False))
        return res
