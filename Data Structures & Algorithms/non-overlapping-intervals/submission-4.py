class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        '''
        sort intervals by start times

        have a counter for current overlap length

        iterate through each interval
            if a given interval overlaps with the previous interval, add 1 to counter
            and take global min

            if not overlap with previous, set counter to 0
        
        trouble here is to find the minimum amount to remove to prevent overlapping


        [   [[.  ].  [.   ]].   ]
        [.   [[   {   ]     ]]. }

        keep track of the prev index of overlap
            when interval[i][0] < interval[prev][1]
                count += 1
                interval[prev][1] = min(interval[prev][1], interval[i][1])
            else
                res += count <- keep track of the intervals from all overlapping sections
                count = 0
                prev = i
        '''

        intervals.sort()
        res = 0
        prevEnd = intervals[0][1]
        for i in range(1, len(intervals)):
            if intervals[i][0] < prevEnd:
                prevEnd = min(intervals[i][1], prevEnd)
                res += 1
            else:
                prevEnd = intervals[i][1]
        return res


