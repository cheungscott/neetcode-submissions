class Solution:
    def numDecodings(self, s: str) -> int:
        memo = [-1 for i in range(len(s))]
        
        def dfs(i):
            if i == len(s):
                return 1
            if memo[i] != -1:
                return memo[i]
            if s[i] == "0":
                return 0
            memo[i] = dfs(i+1) + (dfs(i+2) if i + 2 <= len(s) and (s[i] == "1" or s[i] == "2" and s[i + 1] in "0123456") else 0)
            return memo[i]
        return dfs(0)
            