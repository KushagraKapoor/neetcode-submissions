class Solution:
    def climbStairs(self, n: int) -> int:
        mem=[0]*n

        def dp(i):
            if i>n:
                return 0
            if i==n:
                return 1;
            if mem[i]!=0:
                return mem[i]

            mem[i]=dp(i+1)+dp(i+2)

            return mem[i]

        return dp(0)