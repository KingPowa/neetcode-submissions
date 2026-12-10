class Solution:

    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific, atlantic = set(), set()
        n, m = len(heights), len(heights[0])

        def positions(i, j):
            pos = []
            for k in [-1, 1]:
                if 0 <= i + k < n:
                    pos.append((i+k,j))
                if 0 <= j + k < m:
                    pos.append((i,j+k))
            return pos

        def flow(i, j, sea):
            if (i,j) in sea:
                return

            sea.add((i,j))
            for k, l in positions(i, j):
                if heights[i][j] <= heights[k][l]:
                    flow(k, l, sea)

        for j in range(m):
            if (0,j) not in pacific:
                flow(0, j, pacific)
        for i in range(n):
            if (i,0) not in pacific:
                flow(i, 0, pacific)

        for j in range(m):
            if (n-1,j) not in atlantic:
                flow(n-1, j, atlantic)
        for i in range(n):
            if (i,m-1) not in atlantic:
                flow(i, m-1, atlantic)
        
        return list(pacific.intersection(atlantic))