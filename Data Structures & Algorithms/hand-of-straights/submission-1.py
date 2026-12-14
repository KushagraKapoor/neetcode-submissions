class Solution:
    def isNStraightHand(self, hand: List[int], grs: int) -> bool:

        if len(hand)%grs!=0:
            return False
        

        count={}

        for h in hand:
            count[h]=count.get(h,0)+1
        minH=list(count.keys())
        heapq.heapify(minH)
        while minH:
            first=minH[0]
            for i in range(first,first+grs):
                if i not in count:
                    return False
                
                count[i]-=1
                if count[i]==0:
                    if i!=minH[0]:
                        return False

                    heapq.heappop(minH)

        

        return True