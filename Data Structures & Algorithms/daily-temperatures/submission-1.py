class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res=[0]*len(temperatures)
        stk=[]

        for i,n in enumerate(temperatures):

            while stk and temperatures[stk[-1]]<n:
                temp=stk.pop()
                res[temp]=i-temp
            stk.append(i)

        
        return res