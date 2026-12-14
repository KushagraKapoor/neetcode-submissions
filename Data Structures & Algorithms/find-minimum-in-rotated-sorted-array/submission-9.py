class Solution:
    def findMin(self, nums: List[int]) -> int:
        l=0
        r=len(nums)-1
        curr_min=float("inf")

        while l<r:
            mid=(l+r)//2
            curr_min=min(nums[mid],curr_min)

            if nums[mid]>nums[r]:
                l=mid+1
            
            else:
                r=mid-1
        


        return min(curr_min,nums[l])