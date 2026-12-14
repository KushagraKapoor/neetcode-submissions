class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set=set()
        l=0
        max_len=0

        for r in range(len(s)):
            while s[r] in char_set:
                char_set.remove(s[l])
                l+=1

            char_set.add(s[r])
            temp_len=r-l+1
            max_len=max(max_len,temp_len)

        

        return max_len