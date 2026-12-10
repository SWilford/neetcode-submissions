class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda interval: interval[0])

        merged = [intervals[0]]
    
        for i in range(len(intervals)):
            start = intervals[i][0]
            end = intervals[i][1]

            endOfLast = merged[-1][1]

            if start <= endOfLast:
                merged[-1][1] = max(endOfLast, end)
            else:
                merged.append([start, end])

        return merged




            # if a current interval end at or after the
            # start of the next interval then they touch
            # in other words if the start of current <=
            # the end of the last iterval we checked
            # if this is the case, check if the end of the
            # interval we just checked or this current interval
            # is bigger, take the biggest one (since the current interval
            # could be completely inside our last one),
            # this becomes our latest end
            # if we cant do this, then we have reached the end of an
            # interval so stop there

