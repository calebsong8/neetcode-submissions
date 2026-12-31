"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        times = []
        for interval in intervals:
            times.append((interval.end, -1))
            times.append((interval.start, 1))
            
        # python sorts tuples by first val of the tuple first (time), then by the
        # second val (start or end, where end = -1 < start = 1)
        # don't need the key stuff here because this is automatically how python
        # sorts tuples
        times.sort(key = lambda i : (i[0], i[1]))
        res = curr = 0
        for _, val in times:
            curr += val
            res = max(res, curr)
        return res