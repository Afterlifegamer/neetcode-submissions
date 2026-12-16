class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo={}
        def dfs(i):
            if i in memo:
                return memo[i]
            elif(i>=len(s)):
                return True
            else:
                for word in wordDict:
                    if(s[i:i+len(word)]==word):
                        memo[i]=dfs(i+len(word))
                        if(memo[i]):
                            return memo[i]
                memo[i]=False
                return memo[i]
        return dfs(0)
          
                
        