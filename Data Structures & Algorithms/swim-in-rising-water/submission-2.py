class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        minHeap = [(grid[0][0], 0, 0)]
        visit = set()
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        while minHeap:
            t, r, c = heapq.heappop(minHeap)
            if (r, c) in visit:
                continue
            visit.add((r, c))
            if r == len(grid) - 1 and c == len(grid) - 1:
                return t
            
            for dr, dc in directions:
                neiR, neiC = r + dr, c + dc
                if not (neiR < 0 or neiC < 0 or neiR >= len(grid) or neiC >= len(grid) or (neiR, neiC) in visit):
                    heapq.heappush(minHeap, (max(t, grid[neiR][neiC]), neiR, neiC))
        




