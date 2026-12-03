import math, heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance = []
        res = []
        for x, y in points:
            distance.append((math.sqrt((x)**2 + (y)**2), x, y))
        heapq.heapify(distance)
        for i in range(k):  
            dist, x, y = heapq.heappop(distance)
            res.append([x, y])
        return res