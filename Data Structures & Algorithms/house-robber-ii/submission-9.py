class Solution:
    def rob(self, nums: List[int]) -> int:
        def rn(nums):

            rob1=0
            rob2=0

            for i in nums:

                temp=max(rob1+i,rob2)
                rob1=rob2
                rob2=temp


            return max(rob1,rob2)

        return max(nums[0],rn(nums[1:]),rn(nums[:-1]))



    
