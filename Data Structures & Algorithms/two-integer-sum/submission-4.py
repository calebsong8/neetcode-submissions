class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        if len(nums) == 2:
            return [0, 1]
        stor = {}
        for i, num in enumerate(nums):
            if (target-num) in stor:
                return([stor[target-num], i])
            stor[num] = i
            