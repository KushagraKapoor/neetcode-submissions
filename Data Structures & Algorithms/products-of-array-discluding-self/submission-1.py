class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length=len(nums)
        result=[1] * (len(nums))
        

        for i in range(length):
            result[i]=1
        
        left_prod=1
        for i in range(length):
            result[i]=left_prod
            left_prod*=nums[i]
        
        right_prod=1

        for i in range(length-1,-1,-1):
            result[i]*=right_prod
            right_prod*=nums[i]
        

        return result


        

        