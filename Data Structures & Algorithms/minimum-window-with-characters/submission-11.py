class Solution:
    def minWindow(self, s: str, t: str) -> str:
        window={}
        strr ={}
        have=0
        for i in t:
            strr[i]=strr.get(i,0)+1
        
        need=len(strr)
        res_len=float('inf')
        res=[-1,-1]
        l=0
        for r in range(len(s)):

            window[s[r]]=window.get(s[r],0)+1

            if s[r] in strr and strr[s[r]]==window[s[r]]:
                have+=1
            
            while have==need:
                if r-l+1<res_len:
                    res_len=r-l+1
                    res=[l,r]
                window[s[l]]-=1
                if s[l] in strr and strr[s[l]]>window[s[l]]:
                    have-=1
                l+=1

        l,r=res
        

        return s[l:r+1] if res_len!=float("inf") else ""
