class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()
        memo={}
        def dfs(i,amount):
            if((i,amount)in memo):
                return memo[(i,amount)]
            elif(amount==0):
                return 1
            elif(i>=len(coins) or amount<0):
                return 0
            elif(amount-coins[i]==0):
                    return 1
            else:
                same=dfs(i,amount-coins[i])
                skip=dfs(i+1,amount)
                memo[(i,amount)]=same+skip
                return memo[(i,amount)]
        return dfs(0,amount)
                

        

      



        