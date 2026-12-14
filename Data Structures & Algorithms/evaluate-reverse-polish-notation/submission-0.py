class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stk=[]
        for n in tokens:
            if n=="+":
                stk.append(stk.pop()+stk.pop())
            elif n=="-":
                a=stk.pop()
                b=stk.pop()
                stk.append(b-a)
            elif n=="/":
                a=stk.pop()
                b=stk.pop()
                stk.append(int(b/a))
            elif n=="*":
                stk.append(stk.pop()*stk.pop())
            else:
                stk.append(int(n))

        return stk[0]

        