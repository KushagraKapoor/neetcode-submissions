class Solution:
    def isValid(self, s: str) -> bool:
        stk=[]

        
        for i in s:
            if i in "{[(":
                stk.append(i)
            elif i in "}])":
                if not stk:
                    return False
                p=stk.pop()
                if i=="}":
                   if p=="{":
                     continue
                   else:
                     return False 
                if i==")":
                   if p=="(":
                     continue
                   else:
                     return False 
                if i=="]":
                   if p=="[":
                     continue
                   else:
                     return False 
        
        return not stk

                                