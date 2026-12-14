class Solution:
    def rob(self, nums: List[int]) -> int:
        # Edge cases
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums)
        
        # Helper function to calculate max robbery for a linear list
        def rob_linear(houses: List[int]) -> int:
            rob1, rob2 = 0, 0
            for house in houses:
                temp = max(house + rob1, rob2)
                rob1 = rob2
                rob2 = temp
            return rob2
        
        # Compute max robbery excluding the first house and the last house
        return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))
