class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        min_cost = dict()
        n = len(cost)
        for i, c in reversed(list(enumerate(cost))):
            if (i == n-1) or (i == n-2):
                min_cost[i] = c
            else:
                min_cost[i] = min(min_cost[i+1], min_cost[i+2]) + c
        
        return min(min_cost[0], min_cost[1])







'''
total_costs = {
    0: min(total_costs[i+1], total_costs[i+2]) + cost[i]
    1: 2
    2: 3
}

return min(total_costs[0], total_cost[1])
'''