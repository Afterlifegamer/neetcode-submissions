class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        output=[]
        inserted=False
        for i in range(len(intervals)):
            if(intervals[i][1]<newInterval[0]):
                output.append(intervals[i])
            elif(intervals[i][0]>newInterval[1]):
                output.append(newInterval)
                inserted=True
                output.extend(intervals[i:])
                break
            else:
                    newInterval[0]=min(intervals[i][0],newInterval[0])
                    newInterval[1]=max(intervals[i][1],newInterval[1])
        if(not inserted):
            output.append(newInterval)
        return output

            


        