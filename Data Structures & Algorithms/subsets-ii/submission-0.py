class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        res=[]
        curr=[]
        s=set()
        nums.sort()
        def dfs(i):
            
            if i>=len(nums):
                
                s.add(tuple(curr))
                    
                return
            
            curr.append(nums[i])
            dfs(i+1)
            curr.pop()
            dfs(i+1)

        dfs(0)
        res=list(map(list,s))
        return res
        