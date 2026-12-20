class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        visit = set()
        patterns = defaultdict(set)
        count = 1

        wordList.append(beginWord)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                patterns[pattern].add(word)
        
        q = deque()
        q.append(beginWord)
        visit.add(beginWord)

        while q:
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return count
                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i + 1:]
                    for p in patterns[pattern]:
                        if p not in visit:
                            q.append(p)
                            visit.add(p)
            count += 1
        return 0