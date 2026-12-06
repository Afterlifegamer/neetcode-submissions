import heapq
from collections import defaultdict
class Twitter:

    def __init__(self):
        self.followMap=defaultdict(set)
        self.tweetMap=defaultdict(list)
        self.count=1
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append((-1*self.count,tweetId))
        self.count+=1

    def getNewsFeed(self, userId: int) -> List[int]:
        tweets=self.tweetMap[userId].copy()
        for users in self.followMap[userId]:
            tweets+=self.tweetMap[users]
        heapq.heapify(tweets)
        output=[]
        i=0
        while(tweets and i<10):
            a,b=heapq.heappop(tweets)
            output.append(b)
            i+=1
        return output
        
        
    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if(followeeId in self.followMap[followerId]):
            self.followMap[followerId].remove(followeeId)
