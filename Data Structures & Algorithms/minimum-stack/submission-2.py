class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        #keep track of min 
        minimum = min(val, self.stack[-1][1] if self.stack else val)
        self.stack.append((val, minimum))

    def pop(self) -> None:
        self.stack.pop()
        

    def top(self) -> int:
        #return top of stack
        return self.stack[-1][0]

    def getMin(self) -> int:
        #get the minimum val in stack 
        return self.stack[-1][1]
