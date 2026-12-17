class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo={}
        def dfs(i,can_buy):
            if((i,can_buy) in memo):
                return memo[(i,can_buy)]
            elif(i>=len(prices)):
                return 0
            else:
                if(can_buy):
                    buy=dfs(i+1,False)-prices[i]
                    cooldown=dfs(i+1,True)
                    memo[(i,can_buy)]=max(buy,cooldown)
                    return memo[(i,can_buy)]
                else:
                    sell=dfs(i+2,True)+prices[i]
                    cooldown=dfs(i+1,False)
                    memo[(i,can_buy)]=max(sell,cooldown)
                    return memo[(i,can_buy)]
        return (dfs(0,True))
                

        




        
        