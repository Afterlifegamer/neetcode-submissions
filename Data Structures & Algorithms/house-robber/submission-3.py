class Solution:
    def rob(self, nums: List[int]) -> int:
        house={}
        n=len(nums)
        def dfs(i):
            if i>=n:
                return 0
            if i in house:
                return house[i]
            house[i]=max(dfs(i+1),nums[i]+dfs(i+2))
            return house[i]
        return max(dfs(0),dfs(1))


        
        

