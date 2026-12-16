class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo={}
        def dfs(i,j):
            if((i,j)in memo):
                return memo[(i,j)]
            if(i>=len(nums)):
                return 0
            elif(j==-1 or nums[i]>nums[j]):
                ways=max(1+dfs(i+1,i),dfs(i+1,j))
                memo[(i,j)]=ways
                return memo[(i,j)]
            else:
                ways=dfs(i+1,j)
                memo[(i,j)]=ways
                return memo[(i,j)]
        return dfs(0,-1)
            

        
            
                
            
            
        
        
                