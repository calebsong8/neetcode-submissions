class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        memo = [[-1]*(n+1) for _ in range(n)]

        def dfs(i, prevIdx):
            if i == n:
                return 0
            if memo[i][prevIdx+1] != -1:
                return memo[i][prevIdx+1]
            res = dfs(i+1, prevIdx)
            if prevIdx == -1 or nums[i] > nums[prevIdx]:
                res = max(res, 1 + dfs(i+1, i))
            memo[i][prevIdx+1] = res
            return res
        
        return dfs(0, -1)