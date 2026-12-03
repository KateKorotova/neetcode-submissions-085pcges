class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRECTIONS = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        ROWS = len(grid)
        COLS = len(grid[0])

        def dfs(i, j):
            if i < 0 or i >= ROWS or j < 0 or j >= COLS or grid[i][j] != '1':
                return 
            grid[i][j] = '0' 
            for dr, dc in DIRECTIONS:
                new_r = i + dr
                new_c = j + dc
                dfs(new_r, new_c)

        count = 0
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == '1':
                    dfs(i, j)
                    count += 1
        return count