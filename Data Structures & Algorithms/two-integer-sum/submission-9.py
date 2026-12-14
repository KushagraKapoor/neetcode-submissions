class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        dic1={}


        for i in range(0,len(nums)):
            if target-nums[i] in dic1:
                return [dic1[(target-nums[i])],i]
            dic1[nums[i]]=i

            

        
        