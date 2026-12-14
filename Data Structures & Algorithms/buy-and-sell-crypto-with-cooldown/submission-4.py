class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        def dfs(i,cur_prc):
            if i>=len(prices):
                return 0
            if cur_prc==-1:
                cur_prc=prices[i]
                dfs(i+1,cur_prc)
            
            if prices[i]>cur_prc:
                max_return= max(prices[i]-cur_prc+dfs(i+2,-1),dfs(i+1,cur_prc))
                return max_return
            return max(dfs(i+1,cur_prc),dfs(i+1,-1))


        return dfs(0,prices[0])