class Solution:
    def isPalindrome(self, s: str) -> bool:
        final_str=''
        for subs in s:
            if subs.isalnum():
                final_str+=subs.lower()
            

        print(final_str)
        i=0
        j=len(final_str)-1

        while i<=j:
            if final_str[i]!=final_str[j]:
                return False
            
            i+=1
            j-=1

        
        return True
            