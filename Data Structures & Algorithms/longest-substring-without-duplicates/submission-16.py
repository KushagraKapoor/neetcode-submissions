class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        str_set=set()
        l=0
        res_len=0

        for r in range(len(s)):
            char=s[r]
            if  char in str_set:
                while char in str_set:
                    str_set.remove(s[l])
                    l+=1
                
            str_set.add(char)
            res_len=max(r-l+1,res_len)
                

        

        return res_len

            



            
