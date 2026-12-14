class Solution:
    def isPalindrome(self, s: str) -> bool:
        l=0
     
        clean_char=[]
        for char in s:
            if char.isalnum():
                clean_char.append(char.lower())
        
        s="".join(clean_char)
        r=len(s)-1
        while l<r:
            if s[l]!=s[r]:
                return False
            l+=1
            r-=1
        
        return True
        
