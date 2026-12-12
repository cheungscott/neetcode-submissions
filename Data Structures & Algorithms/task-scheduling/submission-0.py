class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxHeap = [-c for c in count.values()]
        heapq.heapify(maxHeap)

        q = deque()
        time = 0

        while maxHeap or q:
            time += 1

            if not maxHeap:
                time = q[0][1]
            else:
                freq = 1 + heapq.heappop(maxHeap)
                if freq:
                    q.append((freq, time + n))
            
            while q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
        return time