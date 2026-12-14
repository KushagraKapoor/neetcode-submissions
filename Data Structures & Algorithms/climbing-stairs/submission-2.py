class Solution:
    def climbStairs(self, n: int) -> int:
        if n<=2:
            return n


        def dp(i):
            if i==n:
                return 1
            
            if i>n:
                return 0


            res=dp(i+1)+dp(i+2)


            return res
        

        return dp(0)
        