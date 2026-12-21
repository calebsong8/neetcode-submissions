class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        if len(nums) == 2:
            return [0, 1]
        stor = {}
        for i, num in enumerate(nums):
            diff = target-num
            if (diff) in stor:
                return([stor[diff], i])
            stor[num] = i
            