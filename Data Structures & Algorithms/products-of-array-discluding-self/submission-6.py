class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        Pre post
        First multiply first value 
        [1, 2, 3, 4, 5]
        [1, 2, 2*3, 2*4, 2*5]
        [1, 2, 2*3, 2*3*4, 2*3*5]
        ...
        [1, 2, 2*3, 2*3*4, 2*3*4*5]
        [1*5, 2*5, 2*3*5, 2*3*4*5, 2*3*4*5]

        misread just start with [1, 1, 1, 1, 1]
        [1, 1, 2, 2, 2]
        [1, 1, 2, 2*3, 2*3]
        [1, 1, 2, 2*3, 2*3*4]
        [1*2*3*4*5, 1*3*4*5, 2*4*5, 2*3*5, 2*3*4]
        [1, 2, 3, 4, 5]
        [1, 1, 2, 1, 1]
        [1, 1, 2, 2*3, 2*3*4]
        nums[len-1] = nums[-1]
        nums[len-2] = nums[-2]
        iterate through in one pass and multiply multiplicand by prev value to get
        the current, and vice versa
        '''

        copy = [1] * len(nums)
        mult1 = 1
        mult2 = 1
        for i in range(1, len(nums)):
            mult1 *= nums[i-1]
            copy[i] *= mult1

            mult2 *= nums[len(nums)-i]
            copy[len(nums)-i-1] *= mult2
        
        return copy
