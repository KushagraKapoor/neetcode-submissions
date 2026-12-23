class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2!=0:
            return False
        
        stk=[]
        dic={"}":"{",")":"(","]":"["}


        for p in s:
            if p in dic:
              if stk and stk[-1] == dic[p]:
                    stk.pop()
              else:
                return False
            else:
                stk.append(p)

        return True if not stk else False
            