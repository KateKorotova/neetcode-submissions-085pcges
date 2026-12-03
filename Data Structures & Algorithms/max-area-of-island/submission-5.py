class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        DIRECTIONS = [(0,1), (1, 0), (-1, 0), (0,-1)]

        def dfs(i, j):
            if i < 0 or i >=ROWS or j < 0 or j >=COLS or grid[i][j] == 0:
                return 0
            grid[i][j] = 0 
            res = 1
            for dr, dc in DIRECTIONS:
                res += dfs(i+dr, j+dc)
            return res

        ans = 0
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    area = dfs(i, j)
                    ans = max(ans, area)
        return ans