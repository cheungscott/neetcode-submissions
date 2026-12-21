class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        length = len(grid)
        visit = set()
        minHeap = [(grid[0][0], 0, 0)]
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        while minHeap:
            t, r, c = heapq.heappop(minHeap)
            if (r, c) in visit:
                continue
            if r == length - 1 and c == length - 1:
                return t
            visit.add((r, c))

            for dr, dc in directions:
                neiR, neiC = r + dr, c + dc
                if (neiR < 0 or neiC < 0 or neiR >= length or neiC >= length or (neiR, neiC) in visit):
                    continue
                heapq.heappush(minHeap, (max(t, grid[neiR][neiC]), neiR, neiC))
