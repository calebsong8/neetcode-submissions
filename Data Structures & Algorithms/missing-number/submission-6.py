class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        '''
        &
        ^
        !
        |
        '''
        numSum = sum(nums)
        trueSum = 0
        for i in range(len(nums)+1):
            trueSum += i
        return trueSum - numSum
        