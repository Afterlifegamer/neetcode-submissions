class Solution:
    def rob(self, nums: List[int]) -> int:
        house1={}
        house2={}
        n=len(nums)
        if n==1: 
            return nums[0]
        def dfsstart(i):
            if i>=n:
                return 0
            if i in house1:
                return house1[i]
            house1[i]=max(dfsstart(i+1),nums[i]+dfsstart(i+2))
            return house1[i]
        def dfsend(i):
                    if i>=n-1:
                        return 0
                    if i in house2:
                        return house2[i]
                    house2[i]=max(dfsend(i+1),nums[i]+dfsend(i+2))
                    return house2[i]
        return max(dfsstart(1),dfsend(0))
                    




