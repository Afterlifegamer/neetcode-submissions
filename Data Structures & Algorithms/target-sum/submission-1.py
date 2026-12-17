class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo={}
        def dfs(i,amount):
            if((i,amount) in memo):
                return memo[(i,amount)]
            elif(i==len(nums)):
                if(amount==target):
                    return 1
                else:
                    return 0
            else:
                add=dfs(i+1,amount+nums[i])
                sub=dfs(i+1,amount-nums[i])
                memo[(i,amount)]=add+sub
                return memo[(i,amount)]
        return dfs(0,0)

            

        