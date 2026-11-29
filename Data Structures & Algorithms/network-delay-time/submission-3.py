import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Connect all nodes
        graph = defaultdict(list)
        for i, j, time in times:
            graph[i].append((time, j))
        
        # Is node reached and how much time
        reached = dict({node: -1 for node in range(1,n+1)})

        # To explore
        qq = [(0, k)]
        heapq.heapify(qq)
        while len(qq) > 0:
            cost, node = heapq.heappop(qq)
            if reached[node] == -1:
                reached[node] = cost
                for next_cost, next_node in graph[node]:
                    if reached[next_node] == -1:
                        heapq.heappush(qq, (reached[node] + next_cost, next_node))
        
        # Get minimum
        if any((x == -1 for x in reached.values())):
            return -1
        return max(reached.values())
        
        