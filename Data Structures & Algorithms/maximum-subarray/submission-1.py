class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        maxSub,cursum = nums[0],0
        for num in nums:
            if cursum<0:
                cursum=0
            cursum+=num
            maxSub=max(maxSub,cursum)

        
        return maxSub

        