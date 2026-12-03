from collections import deque,Counter
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count=Counter(tasks)
        queue=deque()
        max_heap=[-cnt for cnt in count.values()]
        heapq.heapify(max_heap)
        time=0
        while max_heap or queue:
            time+=1
            while queue and queue[0][0]<=time:
                _,neg=queue.popleft()
                heapq.heappush(max_heap,neg)
            if max_heap:
                temp=heapq.heappop(max_heap)
                temp=temp+1
                if(temp<0):
                    queue.append((time+n+1,temp))
            else:
                time=queue[0][0]-1
        return time


        