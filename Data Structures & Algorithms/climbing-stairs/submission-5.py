class Solution:
    def climbStairs(self, n: int) -> int:
        dp = {1: 1, 2: 2}
        for i in range(2, n):
            dp[i+1] = dp[i] + dp[i-1]
        return dp[n]
