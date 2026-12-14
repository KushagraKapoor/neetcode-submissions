class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair=[]
        for i in range(len(position)):
            pair.append([position[i],speed[i]])
            

        
        pair.sort()
        stk=[]


        for pos,spd in pair[::-1]:

            time=((target-pos)/spd)
            stk.append(time)
            if len(stk)>=2 and stk[-2]>=stk[-1]:
                stk.pop()


        
        return len(stk)


