#435 Non-overlapping Intervals
def eraseOverlapIntervals(intervals):
        intervals.sort()
        cnt = 0
        prev = intervals[0]
        for i in range(1, len(intervals)):
            if intervals[i][0] < prev[1]:
                cnt += 1
                if intervals[i][1] < prev[1]:
                    prev = intervals[i]
            else:
                prev = intervals[i]
        return cnt
print(eraseOverlapIntervals([[1,2],[2,3],[3,4],[1,3]]))