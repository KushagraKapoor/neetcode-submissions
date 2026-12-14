class MinStack:

    def __init__(self):
        self.min_stk=[]
        self.stk=[]
        

    def push(self, val: int) -> None:
        self.stk.append(val)
        if not self.min_stk:
            self.min_stk.append(val)
        else:
            self.min_stk.append(min(val,self.min_stk[-1]))

        

    def pop(self) -> None:
        self.min_stk.pop(-1)
        self.stk.pop(-1)

    def top(self) -> int:
        return self.stk[-1]
        

    def getMin(self) -> int:
        return self.min_stk[-1]
        
