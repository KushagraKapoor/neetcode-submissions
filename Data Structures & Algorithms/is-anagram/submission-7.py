class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic1={}
        dic2={}

        for i in s:
            dic1[i]=1+dic1.get(i,0)
        for i in t:
            dic2[i]=1+dic2.get(i,0)

        return dic1==dic2


        
