class Solution:
    def climbStairs(self, n: int) -> int:
        num_ways=0
        memory={}

        memory[0]=1
        memory[1]=2

        for i in range (2,n):
            
            memory[i]=memory[i-1]+memory[i-2]
            
        return memory[n-1]


        



