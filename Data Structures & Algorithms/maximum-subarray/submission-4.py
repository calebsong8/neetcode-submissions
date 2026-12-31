class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum = res = nums[0]

        for num in nums[1:]:
            maxSum = max(maxSum + num, num)
            res = max(res, maxSum)
        
        return res