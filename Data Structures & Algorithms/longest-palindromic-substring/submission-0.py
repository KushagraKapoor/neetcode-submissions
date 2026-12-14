class Solution:
    def longestPalindrome(self, s: str) -> str:

        palin=""

        for i in range(len(s)):
            for j in range(i,len(s)):
                if self.isPalin(s[i:j+1]):
                    temp=s[i:j+1]
                    if len(temp)>len(palin):
                        palin=temp
                    


        return palin


    def isPalin(self,s):
        
        s_rev=s[::-1]

        return s==s_rev
        