class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res=nums[0]
        curmin=1
        curmax=1
        for num in nums:
            tmp=curmax*num
            curmax=max(curmax*num,num,curmin*num)
            curmin=min(curmin*num,num,tmp)
            res=max(res,curmax)


        
        return res

        
