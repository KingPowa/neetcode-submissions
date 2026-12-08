class Solution:

    def validPositions(self, i, j, n, m):
        positions = []
        for k in [-1, 1]:
            if 0 <= i + k < n:
                positions.append((i+k, j))
            if 0 <= j + k < m:
                positions.append((i, j+k))
        return positions

    def largerNeighbors(self, nums, i, j, n, m):
        positions = self.validPositions(i, j, n, m)
        total = 0
        for k, l in positions:
            if nums[i][j] < nums[k][l]: total+=1
        return total

    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        n, m = len(matrix), len(matrix[0])
        memory = [[] for _ in range(n)]
        ready = []
        for i in range(n):
            for j in range(m):
                memory[i].append([1, self.largerNeighbors(matrix, i, j, n, m)])
                if memory[i][j][1] == 0:
                    ready.append((i,j))

        max_path = 1

        while ready:
            i, j = ready.pop()
            current, neighbors = memory[i][j]
            for x, y in self.validPositions(i, j, n, m):
                if matrix[i][j] > matrix[x][y]:
                    memory[x][y][0] = max(current+1, memory[x][y][0])
                    memory[x][y][1] -= 1
                    if memory[x][y][1] == 0:
                        ready.append((x,y))
                    if memory[x][y][0] > max_path:
                        max_path = memory[x][y][0]
        return max_path
                
