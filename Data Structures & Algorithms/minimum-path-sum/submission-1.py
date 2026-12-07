class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        temp = [0] * n
        temp[0] = grid[0][0]
        for c in range(1, n):
            temp[c] = temp[c - 1] + grid[0][c]
        for r in range(1, m):
            for c in range(n):
                if c > 0:
                    temp[c] = min(temp[c], temp[c - 1]) + grid[r][c]
                else:
                    temp[c] = temp[c] + grid[r][c]

        return temp[n - 1]
