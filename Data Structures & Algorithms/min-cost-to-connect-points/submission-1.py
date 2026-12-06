class DSU:

    def __init__(self,n):
        self.parents = [i for i in range(n)]
        self.size = [1 for _ in range(n)]

    def find(self, p):
        if p != self.parents[p]:
            self.parents[p] = self.find(self.parents[p])
        return self.parents[p]

    def union(self, u, v):
        ru, rv = self.find(u), self.find(v)
        if ru == rv: return False
        if self.size[ru] > self.size[rv]: 
            self.size[ru] += self.size[rv]
            self.parents[rv] = ru
        else:
            self.size[rv] += self.size[ru]
            self.parents[ru] = rv
        return True

class Solution:

    def dist(self, p1, p2):
        (x1, y1), (x2, y2) = p1, p2
        return abs(x1-x2) + abs(y1-y2)

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        graph = set()
        for i in range(len(points)):
            for j in range(i+1, len(points)):
                pi, pj = tuple(points[i]), tuple(points[j])
                graph.add((self.dist(pi,pj), i, j))
        
        graph = sorted(graph)
        dsu = DSU(len(graph)+1)
        total_edges = 0
        total_cost = 0
        for cost, pi, pj in graph:
            if dsu.union(pi, pj):
                total_edges += 1
                total_cost += cost
                if total_edges == len(graph)-1: return total_cost
        return total_cost
        

        