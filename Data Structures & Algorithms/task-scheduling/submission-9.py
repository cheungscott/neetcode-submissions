class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cnt = Counter(tasks)
        maxHeap = [-c for c in cnt.values()]
        heapq.heapify(maxHeap)
        time = 0
        q = deque()

        while maxHeap or q:
            if not maxHeap:
                time = q[0][1]
            else:
                freq = heapq.heappop(maxHeap) + 1
                if freq:
                    q.append([freq, time + n])
            
            while q and q[0][1] == time:
                freq, time = q.popleft()
                heapq.heappush(maxHeap, freq)
            time += 1
        return time
                
