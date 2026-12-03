class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:

        intervals.sort()
        res = []
        print(intervals)
        i = 0
        while i < len(intervals):
            j = i + 1

            start, end = intervals[i]

            while j < len(intervals):
                if start <= intervals[j][0] <= end:
                    end = max(end, intervals[j][1])
                    j += 1
                else:
                    break
            
            res.append([start, end])
            i = j
            
        return res