class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])
        memo = [[-1] * COLS for _ in range(ROWS)] 
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        
        def dfs(r, c, prev):
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or matrix[r][c] <= prev):
                return 0
            
            if memo[r][c] != -1:
                return memo[r][c]
            
            res = 1
            for dr, dc in directions:
                res = max(res, 1 + dfs(r + dr, c + dc, matrix[r][c]))
            memo[r][c] = res
            return res
        
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, -1)
        return max(max(row) for row in memo)