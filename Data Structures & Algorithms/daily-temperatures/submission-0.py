class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stk=[]
        res=[0]*len(temperatures)


        for i,currTemp in enumerate(temperatures):

            while stk and temperatures[stk[-1]]<currTemp:
                temp_loc=stk.pop()
                res[temp_loc]=i-temp_loc
            stk.append(i)

        
        return res
