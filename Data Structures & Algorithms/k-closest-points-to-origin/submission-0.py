import math
import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        output=[]
        for x,y in points:
            distance = math.sqrt((x - 0) ** 2 + (y - 0) ** 2)
            output.append((-1*distance,x,y))
        heapq.heapify(output)
        while(len(output)>k):
            heapq.heappop(output)
        res=[]
        for dist,x,y in output:
            res.append([x,y])
        return res
        
        