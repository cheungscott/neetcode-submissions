class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = [-1 for i in range(amount + 1)]

        def dfs(i):
            if i == 0:
                return 0
            if memo[i] != -1:
                return memo[i]
            
            res = float("inf")
            for c in coins:
                if i - c >= 0:
                    res = min(res, 1 + dfs(i - c))
            memo[i] = res
            return res
        
        return -1 if dfs(amount) == float("inf") else dfs(amount)

