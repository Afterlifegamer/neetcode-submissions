from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        count=Counter(hand)
        hand.sort()
        for num in hand:
            if(count[num]>0):
                for i in range(num,num+groupSize):
                    if(count[i]<=0):
                        return False
                    else:
                        count[i]-=1
        return True




        