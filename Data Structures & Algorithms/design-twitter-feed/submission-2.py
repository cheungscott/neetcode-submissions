class Twitter:

    def __init__(self):
        self.tweetMap = defaultdict(list)
        self.followMap = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([self.time, tweetId])
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        maxHeap = []
        self.followMap[userId].add(userId)
        for followerId in self.followMap[userId]:
            if followerId in self.tweetMap:
                index = len(self.tweetMap[followerId]) - 1
                time, tweetId = self.tweetMap[followerId][index]
                heapq.heappush(maxHeap, (time, tweetId, followerId, index - 1))
        
        while maxHeap and len(res) < 10:
            time, tweetId, followerId, index = heapq.heappop(maxHeap)
            res.append(tweetId)
            
            if index >= 0:
                time, tweetId = self.tweetMap[followerId][index]
                heapq.heappush(maxHeap, (time, tweetId, followerId, index - 1))
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
