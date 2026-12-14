class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        stk=[]


        def dfs(no_open,no_close):
            if no_open==no_close==n:
                res.append("".join(stk))

            
            if no_open<n:
                stk.append("(")
                dfs(no_open+1,no_close)
                stk.pop()

            if  no_close<no_open:
                stk.append(")")
                dfs(no_open,no_close+1)
                stk.pop()
        

        dfs(0,0)


        return res


            