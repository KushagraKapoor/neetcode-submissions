class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        temp_seq=0
        longest=0


        for i in range(len(nums)):
            if nums[i]-1 in nums:
                continue
            elif nums[i]-1 not in nums:
                temp_seq=0
                for j in range(len(nums)):
                    if nums[i]+j in nums:
                        temp_seq+=1
                    else:
                        break
                
            longest=max(temp_seq,longest)
        
        return longest
                    
                 

        