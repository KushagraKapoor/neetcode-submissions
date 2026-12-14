class Solution:
    def countSubstrings(self, s: str) -> int:
        
        def ispalin(l,r):
            count=0
            while l>=0 and r<len(s) and s[l]==s[r]:
                count+=1
                l-=1
                r+=1
            
            return count


        count1=0
        for i in range(len(s)):
            c1=ispalin(i,i)
            c2=ispalin(i,i+1)
            count1=count1+c1+c2



        return count1
