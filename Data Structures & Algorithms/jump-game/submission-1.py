class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n=len(nums)-1
        goal=n
        n-=1
        while(n>=0):
            if(nums[n]+n>=goal):
                goal=n
            
            n-=1
        if(goal==0):
            return True
        else:
            return False

        