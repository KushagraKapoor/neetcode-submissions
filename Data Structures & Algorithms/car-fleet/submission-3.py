class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair=[]
        for i in range(0,len(position)):
            pair.append([position[i],speed[i]])

        stk=[]
        for p,s in sorted(pair)[::-1]:
            stk.append((target-p)/s)
            if len(stk)>=2 and stk[-1]<=stk[-2]:
                stk.pop()
            
        
        return len(stk)

        
        