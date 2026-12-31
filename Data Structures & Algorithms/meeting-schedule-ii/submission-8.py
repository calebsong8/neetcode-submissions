"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        '''
        sweep line algorithm
        '''
        mp = defaultdict(int)

        for interval in intervals:
            mp[interval.start] += 1
            mp[interval.end] -= 1
        
        res = curr = 0

        for time in sorted(mp.keys()):
            curr += mp[time]
            res = max(curr, res)
        
        return res