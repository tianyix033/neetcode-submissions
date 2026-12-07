class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        res = 0

        def dfs(i, j):
            if (i, j) in seen or grid[i][j] == "0":
                return 0
            seen.add((i, j))
            for dirX, dirY in dirs:
                newX = i + dirX
                newY = j + dirY
                if 0 <= newX < len(grid) and 0 <= newY < len(grid[0]) and (newX, newY) not in seen and grid[newX][newY] == "1":
                    dfs(newX, newY)
            return 1

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                res += dfs(i, j)
        return res