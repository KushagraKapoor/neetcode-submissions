class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        mem=[0]*(len(cost)+1)
        mem[0]=0
        mem[1]=0

        for i in range(2,len(cost)+1):

            mem[i]=min(mem[i-1]+cost[i-1],mem[i-2]+cost[i-2])


        
        return mem[len(cost)]



        