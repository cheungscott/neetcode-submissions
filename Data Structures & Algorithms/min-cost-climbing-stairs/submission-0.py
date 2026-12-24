class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        top = len(cost)
        dp = [0] * (top)
        dp[0], dp[1] = cost[0], cost[1]
        for i in range(2, top):
            dp[i] = cost[i] + min(dp[i-1], dp[i-2])
        return min(dp[top - 1], dp[top - 2])