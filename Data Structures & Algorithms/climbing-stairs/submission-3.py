class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        one = 1
        two = 2
        for _ in range(3, n+1):
            one, two = two, one+two
        return two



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