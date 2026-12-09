class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo={}
        def dfs(amount):
            ways=float('inf')
            if(amount<0):
                return -1
            if(amount==0):
                return 0
            if(amount in memo):
                return memo[amount]
            for i in range(len(coins)):
                res=1+dfs(amount-coins[i])
                if(res>0):
                    ways=min(res,ways)
            if(ways==float('inf')):
                memo[amount]=-1
            else:        
                memo[amount]=ways 
            return memo[amount]
        return dfs(amount)



        
        
