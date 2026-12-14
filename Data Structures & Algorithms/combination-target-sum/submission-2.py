class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        
        def comb(i,su,subs):
            if su==target:
                res.append(subs.copy())
                return 
            if i>=len(nums) or su>target:
                return 
            subs.append(nums[i])
            comb(i,su+nums[i],subs)
            subs.pop()
            comb(i+1,su,subs)


        sub=[]
        comb(0,0,sub)
        return res