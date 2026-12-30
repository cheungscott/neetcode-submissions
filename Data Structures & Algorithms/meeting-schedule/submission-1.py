"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda i: i.start)
        curStart, curEnd = 0, 0
        for n in intervals:
            if n.start < curEnd:
                return False
            curStart, curEnd = n.start, n.end
        return True