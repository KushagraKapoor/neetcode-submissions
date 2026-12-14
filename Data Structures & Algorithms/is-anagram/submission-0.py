class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter
        w_c=Counter(s)
        w_c2=Counter(t)

        if w_c==w_c2:
            return True
        
        return False