class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:

        intervals.sort(key=lambda x:x[1])
        res = 0
        e = float('-inf')

        for start, end in intervals:
            
            if e <= start:
                res += 1
                e = end

        return len(intervals) - res
