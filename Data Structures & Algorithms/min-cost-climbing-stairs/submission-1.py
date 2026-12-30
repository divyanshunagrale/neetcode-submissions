class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = dict()
        n = len(cost)
        for i, c in reversed(list(enumerate(cost))):
            if i == n-1 or i == n-2:
                dp[i] = c
            else:
                dp[i] = min(dp[i+1], dp[i+2]) + c
        return min(dp[0], dp[1])