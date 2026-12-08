class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = []
        prev_start, prev_end = intervals[0]
        for curr_start, curr_end in intervals:
            if curr_start <= prev_end:
                prev_end = max(prev_end, curr_end)
            else:
                res.append([prev_start, prev_end])
                prev_start, prev_end = curr_start, curr_end
        res.append([prev_start, prev_end])
        return res