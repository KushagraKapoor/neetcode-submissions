class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result=[]
        nums.sort()
        
        for i in range(len(nums)-2):

            if i>0 and nums[i]==nums[i-1]:
                continue


            left,right=i+1,len(nums)-1

            while right>left:
                total= nums[i]+nums[left]+nums[right]
                if total==0:
                    result.append([nums[i],nums[left],nums[right]])
                   
                    while right>left and nums[left]==nums[left+1]:
                        left=left+1
                    
                    while right>left and nums[right]==nums[right-1]:
                        right=right-1

                    left=left+1
                    right=right-1
                elif total<0:
                    left=left+1
                else:
                    right=right-1
            
        return result

