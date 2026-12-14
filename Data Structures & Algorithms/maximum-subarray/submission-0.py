class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res=nums[0]
        maxi=0
        mini=0

        for num in nums:
            temp=maxi*num
            maxi=max(maxi+num,num,mini+num)
            mini=min(temp,mini+num,num)
            res=max(res,maxi)

        

        return res
        