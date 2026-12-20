class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        self.fresh = 0
        q = deque()
        time = 0

        def rotFruit(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0 or grid[r][c] == 2:
                return
            
            grid[r][c] = 2
            self.fresh -= 1
            q.append((r, c))
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                if grid[r][c] == 1:
                    self.fresh += 1
        
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                rotFruit(r + 1, c)
                rotFruit(r - 1, c)
                rotFruit(r, c + 1)
                rotFruit(r, c - 1)
            if q:
                time += 1

        return time if self.fresh == 0 else -1
                
        
