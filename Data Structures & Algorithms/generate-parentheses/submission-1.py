class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result=[]
        cur=""
        def dfs(curr,open,close):
            if(len(curr)==2*n and open==close):
                result.append(curr)
                return
            if(close>open):
                return
            if(open<n):    
                dfs(curr+'(',open+1,close)
            if(close<open):
                dfs(curr+')',open,close+1)
        dfs("",0,0)
        return result
            
            
     