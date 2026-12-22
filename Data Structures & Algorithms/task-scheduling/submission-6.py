class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cnt = Counter(tasks)
        maxHeap = [-c for c in cnt.values()]
        heapq.heapify(maxHeap)
        q = deque()
        time = 0

        while maxHeap or q:
            if not maxHeap:
                time = q[0][1]
            else:
                time += 1
                freq = heapq.heappop(maxHeap) + 1
                if freq:
                    q.append((freq, time + n))
            
            while q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
        return time

