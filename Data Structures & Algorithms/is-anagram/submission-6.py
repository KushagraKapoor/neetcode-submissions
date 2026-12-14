class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic1={}
        dic2={}

        if(len(s)!=len(t)):
            return False
        
        for i in range(0,len(s)):
            if s[i] not in dic1:
                dic1[s[i]]=1
            else:
                dic1[s[i]]+=1

            if t[i] not in dic2:
                dic2[t[i]]=1

            else:
                dic2[t[i]]+=1
        
        for i in range(0,len(s)):
            if(s[i] not in dic2):
                return False
            elif(dic1[s[i]]!=dic2[s[i]]):
                return False
        
        return True


