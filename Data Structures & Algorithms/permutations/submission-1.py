class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        output=[]
        curr=[]
        visited=[False]*len(nums)
        def dfs(curr,visited):
            if(len(curr)==len(nums)):
                    output.append(curr.copy())
                    return
            for i in range(len(nums)):
                if(visited[i]==False):
                    visited[i]=True
                    curr.append(nums[i])
                    dfs(curr,visited)
                    curr.pop()
                    visited[i]=False
                #dfs(i,curr,visited)
        dfs(curr,visited)
        return output


        



        