class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum=nums[0]
        cumm_sum=0
        for num in nums:
            
            cumm_sum+=num
            max_sum=max(cumm_sum,max_sum)
            if cumm_sum<0:
                cumm_sum=0

        return max_sum
