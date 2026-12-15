class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        visit = set()
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        time = 0

        def rotFruit(r, c):
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0 or grid[r][c] == 2):
                return 
            grid[r][c] = 2
            q.append([r, c])
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append([r, c])
        
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                rotFruit(r + 1, c)
                rotFruit(r - 1, c)
                rotFruit(r, c + 1)
                rotFruit(r, c - 1)
            if q:
                time += 1
        
        return time if not any(1 in row for row in grid) else -1
