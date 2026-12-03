"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda k:k.start)
        if not intervals:
            return True
        prev_end = intervals[0].end
        for i in intervals[1:]:
            if i.start >= prev_end:
                prev_end = i.end
            else:
                return False
        return True
