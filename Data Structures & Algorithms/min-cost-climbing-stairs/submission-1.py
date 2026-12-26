class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = [-1] * len(cost)

        def dfs(i):
            if i == len(cost) - 1:
                return cost[len(cost) - 1]
            elif i == len(cost) - 2:
                return cost[len(cost) - 2]
            if memo[i] != -1:
                return memo[i]
            memo[i] = min(cost[i] + dfs(i + 1), cost[i] + dfs(i + 2))
            return memo[i]
        return min(dfs(0), dfs(1))