class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}

        for i in range(0,len(nums)):
            d=target-nums[i]
            if d in dic:
                return [dic[d],i+1]

            dic[nums[i]]=i+1