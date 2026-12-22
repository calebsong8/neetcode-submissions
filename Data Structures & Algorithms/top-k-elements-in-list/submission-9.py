class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for _ in range(len(nums))]
        counts = {}
        for num in nums:
            counts[num] = 1 + counts.get(num, 0)
        for num in counts:
            freq[counts[num]-1].append(num)
        ret = []
        for i in range(len(nums)-1, -1, -1):
            arr = freq[i]
            if arr != 0:
                for elem in arr:
                    ret.append(elem)
                    if k == len(ret):
                        return ret
        