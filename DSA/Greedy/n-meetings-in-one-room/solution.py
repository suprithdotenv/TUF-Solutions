class Solution:
    def maxMeetings(self, start, end):
        meetings = sorted(zip(end, start))
        count = 0
        last = -1
        for e, s in meetings:
            if s > last:
                count += 1
                last = e
        return count
