class Solution:
    def climbStairs(self, n: int) -> int:
        dp = {1: 1, 2: 2}
        for i in range(3, n+1):
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n]



'''
4:
1 + 3 steps
1 + (1+1+1)
1 + (1+2)
1 + (2+1)

2 + 2 steps
2 + (1+1)
2 + (2)

'''