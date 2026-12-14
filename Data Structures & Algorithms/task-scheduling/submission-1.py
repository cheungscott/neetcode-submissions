class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        time = 0
        cnt = Counter(tasks)
        freq = [-c for c in cnt.values()]
        heapq.heapify(freq)

        q = deque()

        while freq or q:
            time += 1
            if freq:
                count = heapq.heappop(freq) + 1
                if count != 0:
                    q.append([count, time + n])
            
            while q and q[0][1] == time:
                heapq.heappush(freq, q.popleft()[0])
        return time

        