class Solution:
    def canJump(self, nums: List[int]) -> bool:
        #start from last step
        #
        count=0
        #shift target
        target=len(nums)-1
        for i in range(len(nums)-2,-1,-1):
            if i+nums[i]>=target:
                target=i
            
        

        return target==0
                
            
            