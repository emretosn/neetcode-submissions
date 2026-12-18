class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1]) 

        prv, i = 0, 1
        rmv = 0
        while i < len(intervals) :
            if intervals[prv][1] > intervals[i][0]:
                rmv += 1
            else:
                prv = i
            i += 1
        
        return rmv