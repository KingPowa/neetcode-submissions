"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals = sorted(intervals, key=lambda x: x.start)
        booked_rooms = 0
        occupied_rooms_end = []
        heapq.heapify(occupied_rooms_end)
        for i in range(0, len(intervals)):
            if occupied_rooms_end and occupied_rooms_end[0] <= intervals[i].start:
                # Prefer to free this room
                heapq.heappop(occupied_rooms_end)
            else:
                # We need a new room...
                booked_rooms += 1
            # Push the new waiting time, and keep it the lowest
            heapq.heappush(occupied_rooms_end, intervals[i].end)                
        return booked_rooms