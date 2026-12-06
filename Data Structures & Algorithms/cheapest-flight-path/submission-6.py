import heapq

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # Formalise in a graph
        graph = {}
        for flight in flights:
            if flight[0] not in graph:
                graph[flight[0]] = []
            graph[flight[0]].append((flight[1:])) # cost and node
        # Initialise with start and initial cost
        queue = [(0, src, k+1)]
        heapq.heapify(queue)
        explored = {(src, k+1): 0}
        while len(queue) > 0:
            # Traverse the nodes
            cost, current, steps = heapq.heappop(queue)
            if (current, steps) not in explored or explored[(current, steps)] > cost:
                explored[(current, steps)] = cost
            if current == dst: return cost
            elif current != dst and steps > 0:
                # Continue searching
                if current in graph:
                    for layover, layover_cost in graph[current]:
                        if (layover, steps - 1) not in explored or explored[(layover, steps - 1)] > cost + layover_cost:
                            heapq.heappush(queue, (cost + layover_cost, layover, steps - 1))

        return -1


