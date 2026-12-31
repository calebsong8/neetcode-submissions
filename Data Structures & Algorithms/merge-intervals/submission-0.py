class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        '''
        three cases:
        given interval comes before the previous interval
        given interval comes after the previous interval
        given interval overlaps
        '''
        intervals.sort()
        res = []

        for i in range(len(intervals)):
            if len(res) == 0 or res[-1][1] < intervals[i][0]:
                res.append(intervals[i])
            else:
                res[-1][1] = max(res[-1][1], intervals[i][1])
        
        return res