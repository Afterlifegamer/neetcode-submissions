class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo={}
        if amount==0:
            return 0
        def dfs(amount):
            if amount in memo:
                return memo[amount]
            elif(amount==0):
                return 0
            else:
                ways=float("inf")
                for num in coins:
                    if(amount-num>=0):
                        ways=min(ways,1+dfs(amount-num))
                memo[amount]=ways
                return memo[amount]
        dfs(amount)
        if(memo[amount]==float("inf")):
            return -1
        return memo[amount]


        
        
