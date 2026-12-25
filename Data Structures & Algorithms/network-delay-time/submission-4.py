class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(set)
        visit = set()
        for u, v, t in times:
            adj[u].add((v, t))
        minHeap = [(0, k)]

        res = 0
        while minHeap:
            t, v = heapq.heappop(minHeap)
            if v in visit:
                continue
            visit.add(v)
            res = t
            for dst, time in adj[v]:
                heapq.heappush(minHeap, ((res + time), dst))
        
        return -1 if len(visit) != n else res
