class Solution:
    def minWindow(self, s: str, t: str) -> str:
        window={}
        stirng={}

        have=0


        res=[-1,-1]
        res_len=float("inf")
        l=0
        for sub in t:
            stirng[sub]=1+stirng.get(sub,0)

        need=len(stirng)
        for r in range(len(s)):

            c=s[r]

            window[c]=1+window.get(c,0)

            if s[r] in stirng and stirng[s[r]]==window[s[r]]:
                have+=1
            
            while have==need:

                if r-l+1<res_len:
                    res=[l,r]
                    res_len=r-l+1
                
                temporary=s[l]
                window[temporary]-=1
                if temporary in stirng and window[temporary] < stirng[temporary]:
                    have -= 1
                l += 1

        l,r=res
        return s[l:r + 1] if res_len != float("inf") else ""

                





        