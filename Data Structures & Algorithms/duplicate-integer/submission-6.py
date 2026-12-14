class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        dic={}

        for i in range(0,len(nums)):
            if nums[i] not in dic:
                dic[nums[i]]=1;
            elif(dic[nums[i]]==1):
                return True

        
        return False

         