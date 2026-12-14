class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack=[]
        res=[]
        def back_track(open_,close_):
            if open_==close_==n:
                res.append("".join(stack))
                
            if open_ < n :
                stack.append("(")
                back_track(open_+1,close_)
                stack.pop()
            if close_<open_:
                stack.append(")")
                back_track(open_,close_+1)
                stack.pop()
            
        
        back_track(0,0)

        return res


            