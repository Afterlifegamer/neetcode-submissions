class Solution:
    def longestPalindrome(self, s: str) -> str:
        lens=0
        index=0
        def odd(i):
            res=0
            left=i-1
            right=i+1
            while(left>=0 and right <len(s) and s[left]==s[right]  ):
                left-=1
                right+=1
                res=right-left-1
            return res,left+1
        def even(i):
            res=0
            left=i
            right=i+1
            while(left>=0 and right <len(s) and s[left]==s[right] ):
                left-=1
                right+=1
                res=right-left-1
            return res,left+1
        for i in range(len(s)):
                res1,start1=odd(i)
                res2,start2=even(i)
                if(res1>res2 and res1>lens):
                    lens=res1
                    index=start1
                elif(res2>res1 and res2>lens):
                    lens=res2
                    index=start2
        return s[index:index+lens] if lens>0 else (s[0] if s else "")
                

        

        

            
                

            
            
        