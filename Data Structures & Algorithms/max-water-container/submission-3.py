class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l=0
        r=len(heights)-1
        res=0

        while l<r:
            temp=(r-l)*min(heights[r],heights[l])
            res=max(temp,res)
            if heights[r]>heights[l]:
                l+=1
            else:
                r-=1
        
        return res
    
            
        


        
        