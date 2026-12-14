class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        n=len(cost)

        mem=[0]*(n+1)


        min_cost=0
        for i in range(2,len(cost)+1):
            mem[i]=min(cost[i-1]+mem[i-1],cost[i-2]+mem[i-2])

        

        return mem[n]


