class Solution:
    def trap(self, height: List[int]) -> int:
        
        pre=[0]*len(height)
        post=[0]*len(height)


        for i in range(1,len(height)):

            pre[i]=max(pre[i-1],height[i-1])

        
        for i in range(len(height)-2,-1,-1):
            post[i]=max(post[i+1],height[i+1])

        
        

        res=0

        for i in range(len(height)):
            temp=min(pre[i],post[i])-height[i]

            if temp<0:
                temp=0
            
            res+=temp


        
        return res