class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        count = 0
        intervals.sort(key=lambda k:k[0])

        prev_end = intervals[0][1]
        
        for start, end in intervals[1:]:
            if start >= prev_end:
                prev_end = end
            else:
                count+=1
                prev_end = min(end,prev_end)
        return count