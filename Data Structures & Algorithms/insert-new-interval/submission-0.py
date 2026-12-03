class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        
        res = []
        start, end = newInterval
        i = 0
        n = len(intervals)

        while i < n and start > intervals[i][1]:
            res.append(intervals[i])
            i += 1
        
        while i < n and intervals[i][0] <= end:
            start = min(intervals[i][0], start)
            end = max(intervals[i][1], end)
            i += 1
        
        res.append([start, end])

        while i < n:
            res.append(intervals[i])
            i += 1
        
        return res
            

            
            


        