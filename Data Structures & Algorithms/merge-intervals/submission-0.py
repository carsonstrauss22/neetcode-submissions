class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals.sort()

        non_overlapping = [intervals[0]]

        for interval in intervals[1:]:
            start = interval[0]
            end = interval[1]

            prev_end = non_overlapping[-1][1]

            if prev_end >= start:
                non_overlapping[-1][1] = max(end, prev_end)
            else:
                non_overlapping.append(interval)

        return non_overlapping
        