class Solution:
    def checkValidString(self, s: str) -> bool:
        leftmax=0
        leftmin=0
        


        for char in s:
            if char=="(":
                leftmax,leftmin=leftmax+1,leftmin+1
            elif char==")":
                leftmin=leftmin-1
                leftmax=leftmax-1
            else:
                leftmin-=1
                leftmax+=1
            if leftmax<0:
                return False
            if leftmin<0:
                leftmin=0
            
        

        return leftmin==0

        



    