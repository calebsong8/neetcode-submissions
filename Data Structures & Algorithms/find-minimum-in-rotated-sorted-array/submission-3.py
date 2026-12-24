class Solution:
    def findMin(self, nums: List[int]) -> int:
        '''
        two pointers at each end
        goal: isolate the right index by halving each time
        decision on when to halve:
            - if l < (l + r // 2): min is in the right half, move l up
            - else: min is in left half, move r down
        
        4,5,0,1,2,3
        l = 1
        r = 1
        split = 1
        '''

        l, r = 0, len(nums) - 1

        while l < r:
            split = l + (r - l) // 2
            if nums[split] < nums[r]:
                r = split
            else:
                l = split + 1
        
        return nums[r]
