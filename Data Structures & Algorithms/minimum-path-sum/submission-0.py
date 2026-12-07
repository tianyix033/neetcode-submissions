class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        cache = {(0, 0): 0}
        m = len(grid)
        n = len(grid[0])
        
        def helper(x, y):
            if (x, y) in cache:
                return cache[(x, y)]
            res = float('inf')
            if x > 0:
                res = helper(x - 1, y) + grid[x - 1][y] 
            if y > 0:
                res = min(res, helper(x, y - 1) + grid[x][y - 1])
            cache[(x, y)] = res
            return res

        return helper(m - 1, n - 1) + grid[m - 1][n - 1]