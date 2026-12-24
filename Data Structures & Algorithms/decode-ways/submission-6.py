class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [0] * len(s)
        if s[0] == "0":
            return 0
        dp[0] = 1

        for i in range(1, len(s)):
            if s[i] == "0":
                dp[i] = 0
            else:
                dp[i] = dp[i-1]

            if s[i-1] == "1" or (s[i-1] == "2" and s[i] in "0123456"):
                if i >= 2:
                    dp[i] += dp[i-2]
                else:
                    dp[i] += 1
        return dp[-1]