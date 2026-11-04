from collections import defaultdict 
import heapq
class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.timestamp = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timestamp += 1
        self.tweets[userId].append((self.timestamp, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        users = self.following[userId]
        users.add(userId)
        
        heap = []
        
        for authorId in users:
            timeline = self.tweets[authorId]
            if timeline:
                index = len(timeline) - 1
                timestamp, tweetId = timeline[index]
                heapq.heappush(heap, (-timestamp, tweetId, authorId, index))
                
        feed = []
        while heap and len(feed) < 10:
            _, tweetId, authorId, index = heapq.heappop(heap)
            feed.append(tweetId)
            
            index -= 1
            if index >= 0: 
                timestamp, tweetId = self.tweets[authorId][index]
                heapq.heappush(heap, (-timestamp, tweetId, authorId, index))
        return feed
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)