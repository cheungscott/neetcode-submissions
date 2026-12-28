class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        patterns = defaultdict(set)
        wordList.append(beginWord)

        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i+1:]
                patterns[pattern].add(word)
        
        q = deque()
        q.append(beginWord)
        count = 1
        visit = set()

        while q:
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return count
                if word in visit:
                    continue
                visit.add(word)
                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i+1:] 
                    for w in patterns[pattern]:
                        if w not in visit:
                            q.append(w)
            count += 1
        return 0
                    