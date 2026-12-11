from collections import defaultdict
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        dicts=defaultdict(int)
        for i,v in enumerate(s):
            if(i>dicts[v]):
                dicts[v]=i
        i=0
        count=0
        output=[]
        while(i<len(s)):
            curr=dicts[s[i]]
            start=i
            while(i<=curr):
                curr=max(curr,dicts[s[i]])
                i+=1
            if(len(output)>=1):
                output.append(i-start)
            else:
                output.append(i)
        return output

        

        