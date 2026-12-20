class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cnt = Counter(tasks)
        maxHeap = []
        for cnt in cnt.values():
            heapq.heappush(maxHeap, -cnt)
        
        time = 0
        q = deque()

        

        while maxHeap or q:
            time += 1
            if not maxHeap:
                time = q[0][1]
            else:
                freq = heapq.heappop(maxHeap) + 1
                if freq:
                    q.append([freq, time + n])
            
            while q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
        return time
            
                
            