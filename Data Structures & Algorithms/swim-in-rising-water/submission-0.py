class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        length = len(grid)
        beginSquare = grid[0][0]
        endSquare = grid[length - 1][length - 1]
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        visit = set()
        minHeap = [(beginSquare, 0, 0)]
        visit.add((0, 0))

        while minHeap:
            t, r, c = heapq.heappop(minHeap)
            if grid[r][c] == endSquare:
                return t
            
            for dr, dc in directions:
                neiR, neiC = r + dr, c + dc
                if (neiR < 0 or neiC < 0 or neiR >= length or neiC >= length or (neiR, neiC) in visit):
                    continue
                visit.add((neiR, neiC))
                heapq.heappush(minHeap, (max(t, grid[neiR][neiC]), neiR, neiC)) 