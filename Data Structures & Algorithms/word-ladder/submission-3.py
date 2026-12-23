class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordList.append(beginWord)
        patterns = defaultdict(set)

        visit = set()
        count = 1

        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i+1:]
                patterns[pattern].add(word)

        q = deque()
        q.append(beginWord)
        visit.add(beginWord)

        while q:
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return count
                visit.add(word)
                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i+1:]
                    for n in patterns[pattern]:
                        if n not in visit:
                            q.append(n)
                            
            count += 1
        return 0
