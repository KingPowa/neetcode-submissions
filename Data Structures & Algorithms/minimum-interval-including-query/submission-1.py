import heapq

class Solution:

    def __purge(self, hep, q):
        while len(hep) > 0 and hep[0][1][1] < q:
            heapq.heappop(hep)

    def __in(self, interval, q):
        return interval[0] <= q <= interval[1]

    def __first(self, interval, q):
        return interval[0] == q

    def __len(self, interval):
        return interval[1] - interval[0] + 1

    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        sorted_queries_idx = sorted(range(len(queries)), key=lambda k: queries[k])
        sorted_intervals = sorted(intervals)
        result = [-1] * len(queries)
        current_interval = 0
        shortest_interval = []
        current_query = 0

        for i in sorted_queries_idx:
            q = queries[i]
            while current_interval < len(sorted_intervals) and sorted_intervals[current_interval][0] <= q:
                # Push existing
                heapq.heappush(shortest_interval, (self.__len(sorted_intervals[current_interval]), sorted_intervals[current_interval]))
                current_interval += 1
            self.__purge(shortest_interval, q)
            if len(shortest_interval) > 0:
                # take the result
                result[i] = shortest_interval[0][0]

        return result
        