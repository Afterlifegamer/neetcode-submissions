class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        steps={}
        def dfs(i):
            if i>=len(cost):
                return 0
            if i in steps:
                return steps[i]
            steps[i]=cost[i]+min(dfs(i+1),dfs(i+2))
            return steps[i]
        return min(dfs(0),dfs(1))

       
        