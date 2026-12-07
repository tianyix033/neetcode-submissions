class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        def dfs(i, j):
            grid[i][j] = "0"
            for dirX, dirY in dirs:
                newX = i + dirX
                newY = j + dirY
                if 0 <= newX < len(grid) and 0 <= newY < len(grid[0]) and grid[newX][newY] == "1":
                    dfs(newX, newY)

        res = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    res += 1
                    dfs(i, j)

        return res