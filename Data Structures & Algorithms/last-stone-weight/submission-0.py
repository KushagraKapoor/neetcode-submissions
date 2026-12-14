class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return None
        if len(stones)==1:
            return stones[0]

        for i in range(len(stones)):
            stones[i]*=-1
        heapq.heapify(stones)
        

        while len(stones)>1:
            s1=heapq.heappop(stones)
            s2=heapq.heappop(stones)

            if s2>s1:
                heapq.heappush(stones,s1-s2)
            elif (s1==s2):
                continue
            
        
        stones.append(0)


        return abs(stones[0])
        