class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for _ in range(len(nums)+1)]
        counts = {}

        for num in nums:
            counts[num] = 1 + counts.get(num, 0)
        for num, cnt in counts.items():
            freq[cnt].append(num)
        
        ret = []
        for i in range(len(freq)-1, 0, -1):
            for elem in freq[i]:
                ret.append(elem)
                if k == len(ret):
                    return ret
        