"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        intervals.sort(key = lambda k:k.start)
        prev_end = [intervals[0].end]
        for i in intervals[1:]:
            if i.start >= prev_end[0]:
                heapq.heappop(prev_end)
            heapq.heappush(prev_end,i.end)
        return len(prev_end)

