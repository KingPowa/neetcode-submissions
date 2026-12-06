class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = {}
        degrees = defaultdict(int)
        for src, dst in tickets:
            if src not in graph:
                graph[src] = []
            graph[src].append(dst)
            degrees[dst] += 1
        for element in graph:
            graph[element] = sorted(graph[element], reverse=True)
        
        visited = {}
        path = []
        node_to_visit = ["JFK"]
        while node_to_visit:
            current = node_to_visit[-1]
            if current in graph and graph[current]:
                next_node = graph[current].pop()
                node_to_visit.append(next_node)
            else:
                path.append(node_to_visit.pop())
        
        return path[::-1]
