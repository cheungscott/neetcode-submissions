class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        visit = set()
        parent = defaultdict(set)
        count = 1

        for i in range(len(beginWord)):
            pattern = beginWord[:i] + "*" + beginWord[i + 1:]
            parent[pattern].add(beginWord)
        for n in wordList:
            for i in range(len(n)):
                pattern = n
                pattern = n[:i] + "*" + n[i + 1:]
                parent[pattern].add(n)

        q = deque()
        q.append(beginWord)
        visit.add(beginWord)

        while q:
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return count

                for i in range(len(word)):
                    pattern = word
                    pattern = word[:i] + "*" + word[i + 1:]
                    for nei in parent[pattern]:
                        if nei not in visit:
                            visit.add(nei)
                            q.append(nei)

            count += 1
        
        return 0