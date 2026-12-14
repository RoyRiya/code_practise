class MinStack:

    def __init__(self):
        self.stack=[]
        self.extra_stack=[]
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.extra_stack)>0:
            if val<=self.extra_stack[-1]:
                self.extra_stack.append(val)
        else:
            self.extra_stack.append(val)


    def pop(self) -> None:
        if len(self.stack)>0:
            if self.stack[-1]==self.extra_stack[-1]:
                self.stack.pop(-1)
                self.extra_stack.pop(-1)
            else:
                self.stack.pop(-1)
        
        

    def top(self) -> int:
        if len(self.stack)>0:
            return self.stack[-1]
        

    def getMin(self) -> int:
        if len(self.extra_stack)>0:
            return self.extra_stack[-1]

        
