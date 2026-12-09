class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if(sum(gas)<sum(cost)):
            return -1
        total=gas[0]-cost[0]
        index=0
        for i in range(1,len(gas)):
            if(total<0):
                index=i
                total=0
            total+=gas[i]
            total-=cost[i]
        return index


        