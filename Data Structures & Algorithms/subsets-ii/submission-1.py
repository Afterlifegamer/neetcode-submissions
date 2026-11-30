class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output=[]
        curr=[]
        def dfs(i,curr):
            if(i>=len(nums)):
                output.append(curr.copy())
                return
            curr.append(nums[i])
            dfs(i+1,curr)
            curr.pop()
            number=nums[i]
            while(i<len(nums) and nums[i]==number):
                i+=1
            dfs(i,curr)
        dfs(0,curr)
        return output
        
        
        