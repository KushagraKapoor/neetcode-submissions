class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        l=set(nums)
        print(l)
        print(nums)
        return len(nums)!=len(set(nums))