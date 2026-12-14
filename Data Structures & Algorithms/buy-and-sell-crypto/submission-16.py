class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=0
        prof=0
        r=1
        while r<len(prices):
            temp_prof=prices[r]-prices[l]
            if temp_prof>0:
                prof=max(prof,temp_prof)
            if prices[r]<prices[l]:
                l=r
            r+=1
        


        return prof
