class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        maxArea = 0
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        self.area = 0
        def dfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0:
                return
            grid[r][c] = 0
            self.area += 1

            for dr, dc in directions:
                dfs(r + dr, c + dc)
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    self.area = 0
                    dfs(r, c)
                maxArea = max(maxArea, self.area)
        return maxArea