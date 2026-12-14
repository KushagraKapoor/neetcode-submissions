class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        mem=[0]*(n+1)
        max_amt=0



        def dfs(i):
            if i>=len(nums):
                return 0
            

            if mem[i]!=0:
                return mem[i]

            
            mem[i]=max(dfs(i+1),dfs(i+2)+nums[i])

            return mem[i]


        
        return dfs(0)


