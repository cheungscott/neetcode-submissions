import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = []
        for n in stones:
            maxHeap.append(-n)
        heapq.heapify(maxHeap)
        while len(maxHeap) > 0:
            if len(maxHeap) == 1:
                return -(maxHeap[0])
            x, y = heapq.heappop(maxHeap), heapq.heappop(maxHeap)
            if x == y:
                continue
            else:
                z = abs(y - x)
                heapq.heappush(maxHeap, -z)
        return 0            