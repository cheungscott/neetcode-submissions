class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)
        visit = set()
        adj = [[] for i in range(N)]
        for i in range(N):
            x1, y1 = points[i]
            for j in range(i + 1, N):
                x2, y2 = points[j]
                distance = abs(x1 - x2) + abs(y1 - y2)
                adj[i].append((distance, j))
                adj[j].append((distance, i))
        
        minHeap = []
        res = 0

        heapq.heappush(minHeap, (0, 0))
        while minHeap:
            cost, i = heapq.heappop(minHeap)
            if i in visit:
                continue
            visit.add(i)
            res += cost

            for neiCost, nei in adj[i]:
                if nei not in visit:
                    heapq.heappush(minHeap, (neiCost, nei))
        return res