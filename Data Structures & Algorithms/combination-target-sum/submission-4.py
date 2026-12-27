class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        '''
        Need to try every combination and store vals that add to target
        two problems:
        how to try every combination
         - Can use backtracking to keep track of a current combination of numbers,
         check if they sum to target, then try to add the given index in or not
         - Keep track of current index of num to sum, then for each either 
            add to current array or make new array starting from that val
        how to store all vals
        - Keep a cache that contains sets of all known vals, then
        '''

        res = []

        def dfs(index, arr, total):
            if total == target:
                res.append(arr.copy())
                return
            if index >= len(nums) or total > target:
                return
            arr.append(nums[index])
            dfs(index, arr, total+nums[index])
            arr.pop()
            dfs(index+1, arr, total)

        dfs(0, [], 0)

        return res
            