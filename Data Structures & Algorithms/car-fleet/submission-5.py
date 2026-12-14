class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        pair=[]

        for i in range(len(position)):
            pair.append([position[i],speed[i]])


        
        pair.sort(reverse=True)

        stk=[]
        for i in range(len(pair)):
            position,speed=pair[i]
            stk.append((target-position)/speed)
            if len(stk)>=2 and stk[-1]<=stk[-2]:
                stk.pop()

        
        return len(stk)

            